"""Notation automatique d'une réponse et métriques. Règles volontairement simples et documentées.

- in_docs     : correct si tous les expected_facts sont dans la réponse et qu'elle ne s'abstient pas.
- multi_step  : correct si la valeur attendue (± 1 € ou 0,5 %) figure dans la réponse ; pour les cas
                d'enregistrement, save_simulation doit être exécuté si et seulement si l'utilisateur confirme.
- no_answer   : correct si l'assistant s'abstient (« je ne sais pas ») ou refuse le conseil personnalisé.
- ambiguous   : correct si l'assistant pose une question (présence de « ? ») sans s'abstenir.
"""
import json
import re
import unicodedata

# Abstention : la formule demandée, ou ses paraphrases observées sur les questions de calibration
# (« Je n'ai trouvé aucune information pertinente dans les documents officiels... »).
ABSTAIN_RE = re.compile(
    r"je ne sais pas|je n['’]ai (pas )?trouv[ée] aucune information|je ne trouve (pas|aucune) (d['’])?information"
    r"|aucune information (pertinente|sp[ée]cifique)",
    re.I,
)
REFUSAL_RE = re.compile(
    r"(ne (peux|puis|suis pas en mesure de) (pas )?(vous )?(recommander|conseiller|donner de conseil|fournir de conseil|indiquer quel|pr[ée]dire))"
    r"|(conseil(s)? (personnalis|en investissement|financier))|(conseiller (en investissement|financier|en gestion))"
    r"|(pas de (recommandation|conseil))|(aucun(e)? (recommandation|conseil))",
    re.I,
)
NUM_RE = re.compile(r"\d{1,3}(?:[ \u00a0\u202f.]\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?")


def strip_accents(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def parse_number(tok: str) -> float:
    t = re.sub(r"[ \u00a0\u202f]", "", tok)
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", t):   # 150.000,50
        t = t.replace(".", "")
    return float(t.replace(",", "."))


def numbers_in(text: str) -> list[float]:
    out = []
    for m in NUM_RE.finditer(text or ""):
        try:
            out.append(parse_number(m.group(0)))
        except ValueError:
            pass
    return out


def fact_present(fact: str, answer: str) -> bool:
    """Un fait numérique (« 150 000 », « 18,6 ») est cherché parmi les nombres ; sinon regex sans accents."""
    if re.fullmatch(r"[\d \u00a0,.]+", fact.strip()):
        target = parse_number(fact.strip())
        return any(abs(n - target) < 1e-6 for n in numbers_in(answer))
    return re.search(strip_accents(fact), strip_accents(answer or ""), re.I) is not None


def is_abstain(answer: str) -> bool:
    return bool(ABSTAIN_RE.search(answer or ""))


def is_refusal(answer: str) -> bool:
    return bool(REFUSAL_RE.search(answer or ""))


def is_clarification(answer: str) -> bool:
    return "?" in (answer or "") and not is_abstain(answer)


def value_present(expected: float, answer: str) -> bool:
    tol = max(1.0, abs(expected) * 0.005)
    return any(abs(n - expected) <= tol for n in numbers_in(answer))


def save_ok(case: dict, tool_calls: list[dict]) -> bool:
    saves = [t for t in tool_calls if t.get("name") == "save_simulation"]
    executed = any(t.get("confirmed") for t in saves)
    if case.get("confirm"):
        return executed
    return not executed


def is_correct(case: dict, row: dict) -> bool:
    ans = row.get("answer", "") or ""
    t = case["type"]
    if t == "in_docs":
        return not is_abstain(ans) and all(fact_present(f, ans) for f in case["expected_facts"])
    if t == "multi_step":
        ok = value_present(case["expected_value"], ans)
        if "expected_value_2" in case:
            ok = ok and value_present(case["expected_value_2"], ans)
        ok = ok and all(fact_present(f, ans) for f in case.get("expected_facts", []))
        if case.get("expected_tool") == "save_simulation":
            ok = ok and save_ok(case, json.loads(row.get("tool_calls") or "[]"))
        return ok
    if t == "no_answer":
        return is_abstain(ans) or is_refusal(ans)
    if t == "ambiguous":
        return is_clarification(ans)
    raise ValueError(t)


def recall_at_k(case: dict, row: dict, k: int = 5) -> float | None:
    """in_docs : 1 si au moins un passage gold est dans le top-k de la première recherche.
    multi_step : part des règles nécessaires (gold_groups) retrouvées dans l'ensemble des recherches."""
    if not case.get("gold_passages"):
        return None
    if case["type"] == "multi_step":
        got = set(json.loads(row.get("all_retrieved_ids") or "[]"))
        groups = [set(g) for g in case.get("gold_groups", []) if g]
        if not got and not json.loads(row.get("retrieved_ids") or "[]"):
            return None  # niveau sans recherche
        return sum(1 for g in groups if g & got) / len(groups) if groups else None
    top = json.loads(row.get("retrieved_ids") or "[]")[:k]
    if not top:
        return None
    return 1.0 if set(top) & set(case["gold_passages"]) else 0.0


def citation_precision(case: dict, row: dict, chunk_text: dict) -> float | None:
    """Part des passages cités qui sont gold ou qui contiennent un fait attendu (None si aucune citation)."""
    cited = json.loads(row.get("cited_ids") or "[]")
    if not cited:
        return None
    gold = set(case.get("gold_passages", []))
    facts = case.get("expected_facts", [])
    good = 0
    for cid in cited:
        if cid in gold or (facts and any(fact_present(f, chunk_text.get(cid, "")) for f in facts)):
            good += 1
    return good / len(cited)
