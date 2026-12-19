"""Niveau 3b : variante CRAG (Corrective RAG, simplifiée).

1. Recherche hybride + reranking.
2. Si le meilleur score du reranker est sous le seuil « faible », le LLM reformule la requête
   (mots-clés du vocabulaire fiscal officiel) et on relance une recherche.
3. On garde les meilleurs passages des deux recherches ; si c'est encore faible, abstention.
"""
from src import config, llm
from src.retrieval.hybrid import HybridRetriever, Retrieval

REWRITE_PROMPT = """Reformule cette question en une requête de recherche courte pour des documents fiscaux \
officiels français (BOFiP, service-public.fr). Utilise le vocabulaire administratif (ex. « rachat » pour un retrait \
d'assurance-vie, « prélèvements sociaux », « plan d'épargne en actions »). Réponds uniquement par la requête.

Question : {q}"""


def crag_search(retriever: HybridRetriever, query: str, seed: int = 1) -> tuple[Retrieval, llm.Usage, dict]:
    cfg = config.load()
    usage = llm.Usage()
    first = retriever.search(query, rerank=True)
    info = {"rewritten": None, "first_score": first.top_score}
    if first.top_score >= cfg["crag"]["weak_threshold"]:
        return first, usage, info
    rw = llm.chat([{"role": "user", "content": REWRITE_PROMPT.format(q=query)}], seed=seed, temperature=0.0)
    usage.add(rw.usage)
    new_q = rw.text.strip().strip('"«» ').splitlines()[0] if rw.text.strip() else query
    info["rewritten"] = new_q
    second = retriever.search(new_q, rerank=True)
    merged = {p["chunk_id"]: p for p in first.passages}
    for p in second.passages:
        if p["chunk_id"] not in merged or p["rerank"] > merged[p["chunk_id"]]["rerank"]:
            merged[p["chunk_id"]] = p
    top = sorted(merged.values(), key=lambda p: -p["rerank"])[: cfg["retrieval"]["top_k"]]
    best = top[0]["rerank"] if top else 0.0
    return Retrieval(top, best, best < cfg["rerank"]["abstain_threshold"]), usage, info
