"""Reciprocal Rank Fusion écrite sans framework (Cormack et al., 2009).

RRF(d) = Σ_listes 1 / (k + rang(d)), rang commençant à 1. Seul le rang compte : pas besoin de
normaliser des scores BM25 et cosinus qui ne sont pas sur la même échelle.
"""
from collections import defaultdict


def rrf(rankings: list[list[int]], k: int = 60) -> list[tuple[int, float]]:
    scores: dict[int, float] = defaultdict(float)
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            scores[doc] += 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda x: (-x[1], x[0]))
