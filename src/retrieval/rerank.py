"""Niveau 3a : reranking des candidats par un cross-encoder multilingue (bge-reranker-v2-m3).

Le cross-encoder lit la question et le passage ensemble : plus lent qu'un bi-encodeur, mais plus précis.
On ne l'applique qu'aux 30 meilleurs candidats de la recherche hybride.
"""
import functools

from src import config


@functools.lru_cache(maxsize=1)
def _model():
    from sentence_transformers import CrossEncoder
    return CrossEncoder(config.load()["rerank"]["model"], max_length=512)


def rerank(query: str, passages: list[dict]) -> list[tuple[dict, float]]:
    """Renvoie les passages triés avec un score dans [0, 1] (sigmoïde du logit)."""
    if not passages:
        return []
    import torch
    scores = _model().predict([(query, p["text"]) for p in passages], activation_fn=torch.nn.Sigmoid())
    return sorted(zip(passages, [float(s) for s in scores]), key=lambda x: -x[1])
