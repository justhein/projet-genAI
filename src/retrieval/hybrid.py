"""Recherche hybride BM25 + dense fusionnée par RRF, avec seuil d'abstention et reranking optionnel."""
import functools
import json
from dataclasses import dataclass

from src import config
from src.retrieval.bm25 import BM25
from src.retrieval.dense import DenseIndex
from src.retrieval.rrf import rrf


@dataclass
class Retrieval:
    passages: list[dict]   # top-k, chaque passage porte ses scores
    top_score: float       # score utilisé pour l'abstention (cosinus dense, ou score du reranker)
    abstain: bool


def load_chunks() -> list[dict]:
    with open(config.path("chunks"), encoding="utf-8") as f:
        return [json.loads(line) for line in f]


class HybridRetriever:
    def __init__(self, chunks: list[dict] | None = None):
        self.chunks = chunks or load_chunks()
        self.bm25 = BM25([c["text"] for c in self.chunks])
        self.dense = DenseIndex(self.chunks)
        self.cfg = config.load()

    def candidates(self, query: str, n: int) -> list[dict]:
        rc = self.cfg["retrieval"]
        bm = self.bm25.search(query, rc["candidates"])
        dense_scores = self.dense.scores(query)
        dn = sorted(range(len(dense_scores)), key=lambda i: -dense_scores[i])[: rc["candidates"]]
        bm_score = dict(bm)
        fused = rrf([[i for i, _ in bm], dn], k=rc["rrf_k"])[:n]
        out = []
        for rank, (i, score) in enumerate(fused, 1):
            out.append({**self.chunks[i], "rrf": score, "rank": rank,
                        "dense": float(dense_scores[i]), "bm25": bm_score.get(i, 0.0)})
        return out

    def search(self, query: str, k: int | None = None, rerank: bool = False) -> Retrieval:
        rc = self.cfg["retrieval"]
        k = k or rc["top_k"]
        if not rerank:
            top = self.candidates(query, k)
            best = max((p["dense"] for p in top), default=0.0)
            return Retrieval(top, best, best < rc["abstain_threshold"])
        from src.retrieval.rerank import rerank as do_rerank
        cands = self.candidates(query, self.cfg["rerank"]["candidates"])
        ranked = do_rerank(query, cands)[:k]
        top = [{**p, "rerank": s, "rank": r} for r, (p, s) in enumerate(ranked, 1)]
        best = top[0]["rerank"] if top else 0.0
        return Retrieval(top, best, best < self.cfg["rerank"]["abstain_threshold"])


@functools.lru_cache(maxsize=1)
def get_retriever() -> HybridRetriever:
    return HybridRetriever()
