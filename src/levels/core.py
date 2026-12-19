"""Les quatre niveaux, avec une interface unique : answer(question, level, variant, seed, ...) -> dict.

Niveau 0 : LLM seul.             Niveau 1 : RAG hybride (BM25 + dense + RRF) avec citations et seuil.
Niveau 2 : agent outillé.         Niveau 3 : niveau 2 + reranking (variant « rerank »), puis + CRAG (« crag »).
Le niveau 1 accepte aussi les variantes rerank / crag pour mesurer leur effet sur la recherche seule.

Toutes les réponses renvoient les mêmes champs, pour que eval.py les note de la même façon.
"""
import json
import re
from typing import Callable

from src import config, llm, prompts
from src.retrieval.hybrid import Retrieval, get_retriever
from src.tools import registry

NUDGE = ("Tu n'as consulté aucun document. Appelle maintenant l'outil search_docs (ou simulate_withdrawal / "
         "compare_envelopes si c'est un calcul) avant de répondre. Si ma demande est ambiguë ou s'il manque une "
         "information indispensable, pose plutôt ta question de précision.")

CITE_RE = re.compile(r"\[(\d+(?:\s*[,;]\s*\d+)*)\]")


def extract_citations(text: str) -> list[int]:
    nums = []
    for m in CITE_RE.finditer(text):
        for n in re.split(r"\s*[,;]\s*", m.group(1)):
            if n.isdigit() and int(n) not in nums:
                nums.append(int(n))
    return nums


def _retrieve(query: str, variant: str, seed: int) -> tuple[Retrieval, llm.Usage, dict]:
    r = get_retriever()
    if variant == "crag":
        from src.retrieval.crag import crag_search
        return crag_search(r, query, seed)
    return r.search(query, rerank=(variant == "rerank")), llm.Usage(), {}


def _result(answer: str, usage: llm.Usage, **kw) -> dict:
    base = {"answer": answer, "retrieved_ids": [], "all_retrieved_ids": [], "cited_ids": [], "tool_calls": [],
            "threshold_abstain": False, "prompt_tokens": usage.prompt_tokens,
            "completion_tokens": usage.completion_tokens, "latency_s": round(usage.latency_s, 2), "llm_calls": usage.calls}
    base.update(kw)
    return base


# ---------------------------------------------------------------- niveau 0
def level0(question: str, seed: int = 1, temperature: float | None = None) -> dict:
    msgs = [{"role": "system", "content": prompts.SYSTEM}, {"role": "user", "content": question}]
    r = llm.chat(msgs, seed=seed, temperature=temperature)
    return _result(r.text, r.usage)


# ---------------------------------------------------------------- niveau 1
def level1(question: str, seed: int = 1, temperature: float | None = None, variant: str = "base") -> dict:
    ret, usage, info = _retrieve(question, variant, seed)
    ids = [p["chunk_id"] for p in ret.passages]
    if ret.abstain:
        ans = f"{prompts.ABSTAIN}. Les documents officiels dont je dispose ne contiennent pas cette information."
        return _result(ans, usage, retrieved_ids=ids, all_retrieved_ids=ids, threshold_abstain=True,
                       top_score=round(ret.top_score, 4), retrieval_info=info)
    user = f"{prompts.RAG_INSTRUCTIONS}\n\nPassages :\n{prompts.format_passages(ret.passages)}\n\nQuestion : {question}"
    msgs = [{"role": "system", "content": prompts.SYSTEM}, {"role": "user", "content": user}]
    r = llm.chat(msgs, seed=seed, temperature=temperature)
    usage.add(r.usage)
    cited = [ids[n - 1] for n in extract_citations(r.text) if 1 <= n <= len(ids)]
    return _result(r.text, usage, retrieved_ids=ids, all_retrieved_ids=ids, cited_ids=cited,
                   top_score=round(ret.top_score, 4), retrieval_info=info)


# ---------------------------------------------------------------- niveau 2 (et 3)
def _auto_confirm(_name, _args) -> bool:
    return False


def agent(question: str, seed: int = 1, temperature: float | None = None, variant: str = "base",
          confirm_fn: Callable[[str, dict], bool] = _auto_confirm, verbose: bool = False) -> dict:
    """Boucle d'agent écrite sans framework : le modèle choisit un outil, on l'exécute, on lui renvoie le résultat."""
    max_steps = config.load()["agent"]["max_steps"]
    usage = llm.Usage()
    seen: list[dict] = []           # passages déjà montrés au modèle, numérotés globalement [1..n]
    first_ids: list[str] | None = None
    traces = []

    def search_fn(query: str) -> dict:
        nonlocal first_ids
        ret, u, info = _retrieve(query, variant, seed)
        usage.add(u)
        if first_ids is None:
            first_ids = [p["chunk_id"] for p in ret.passages]
        if ret.abstain:
            return {"passages": [], "message": "Aucun passage suffisamment pertinent dans les documents officiels."}
        out = []
        for p in ret.passages:
            known = next((i for i, s in enumerate(seen, 1) if s["chunk_id"] == p["chunk_id"]), None)
            if known is None:
                seen.append(p)
                known = len(seen)
            out.append({"n": known, "source": f"{p['source']} {p['doc_id']}", "texte": p["text"]})
        return {"passages": out, "consigne": "Cite ces passages sous la forme [n]."}

    msgs = [{"role": "system", "content": prompts.SYSTEM + "\n\n" + prompts.AGENT_INSTRUCTIONS},
            {"role": "user", "content": question}]
    answer = None
    nudged = False
    for _ in range(max_steps):
        r = llm.chat(msgs, tools=registry.TOOLS, seed=seed, temperature=temperature)
        usage.add(r.usage)
        if not r.tool_calls:
            # Garde-fou : un modèle 7B répond souvent « je ne sais pas » de mémoire sans utiliser ses outils.
            # S'il n'a encore rien cherché, on le relance une fois pour qu'il consulte les documents.
            if not traces and not nudged:
                nudged = True
                msgs.append({"role": "assistant", "content": r.text or ""})
                msgs.append({"role": "user", "content": NUDGE})
                continue
            answer = r.text
            break
        msgs.append({"role": "assistant", "content": r.text or "", "tool_calls": r.tool_calls})
        for call in r.tool_calls:
            fn = call.get("function", {})
            name, args = fn.get("name", ""), fn.get("arguments") or {}
            if isinstance(args, str):
                try:
                    args = json.loads(args)
                except json.JSONDecodeError:
                    args = {}
            result, trace = registry.execute(name, args, search_fn, confirm_fn)
            traces.append(trace)
            if verbose:
                print(f"  → {name}({json.dumps(args, ensure_ascii=False)[:200]})")
            msgs.append({"role": "tool", "tool_name": name, "content": json.dumps(result, ensure_ascii=False)})
    if answer is None:
        answer = "Je n'ai pas pu terminer : nombre maximal d'étapes atteint."
    all_ids = [p["chunk_id"] for p in seen]
    cited = [all_ids[n - 1] for n in extract_citations(answer) if 1 <= n <= len(all_ids)]
    return _result(answer, usage, retrieved_ids=first_ids or [], all_retrieved_ids=all_ids, cited_ids=cited,
                   tool_calls=traces)


def answer(question: str, level: int, variant: str = "base", seed: int = 1, temperature: float | None = None,
           confirm_fn: Callable[[str, dict], bool] = _auto_confirm, verbose: bool = False) -> dict:
    if level == 0:
        return level0(question, seed, temperature)
    if level == 1:
        return level1(question, seed, temperature, variant)
    if level in (2, 3):
        if level == 3 and variant == "base":
            variant = "rerank"
        return agent(question, seed, temperature, variant, confirm_fn, verbose)
    raise ValueError(f"niveau inconnu : {level}")
