"""Calibre les seuils d'abstention sur eval/calibration.jsonl (questions À PART du jeu de test).

Pour chaque question : meilleur cosinus dense (niveau 1) et meilleur score du reranker (niveau 3).
Le seuil retenu maximise l'exactitude « répondre / s'abstenir » sur ces questions ; à égalité, on prend
le milieu de l'intervalle. --write met à jour config.yaml.
"""
import argparse
import json
import re

from src import config
from src.retrieval.hybrid import get_retriever


def best_threshold(pos: list[float], neg: list[float]) -> tuple[float, float]:
    cands = sorted(set(pos + neg))
    best = (-1.0, 0.0)
    for i in range(len(cands) - 1):
        t = (cands[i] + cands[i + 1]) / 2
        acc = (sum(p >= t for p in pos) + sum(n < t for n in neg)) / (len(pos) + len(neg))
        if acc > best[0]:
            best = (acc, t)
    return best[1], best[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--no-rerank", action="store_true")
    args = ap.parse_args()
    qs = [json.loads(l) for l in open(config.path("calibration"), encoding="utf-8") if l.strip()]
    r = get_retriever()
    rows = []
    for q in qs:
        dense = r.search(q["question"]).top_score
        rr = None if args.no_rerank else r.search(q["question"], rerank=True).top_score
        rows.append((q, dense, rr))
        print(f"{q['id']} answerable={q['answerable']!s:5} dense={dense:.3f} rerank={'' if rr is None else f'{rr:.3f}'}  {q['question'][:60]}")
    td, ad = best_threshold([d for q, d, _ in rows if q["answerable"]], [d for q, d, _ in rows if not q["answerable"]])
    print(f"\nSeuil dense : {td:.3f} (exactitude {ad:.0%} sur la calibration)")
    text = (config.ROOT / "config.yaml").read_text(encoding="utf-8")
    text = re.sub(r"(retrieval:(?:.|\n)*?abstain_threshold: )[0-9.]+", rf"\g<1>{td:.3f}", text, count=1)
    if not args.no_rerank:
        tr, ar = best_threshold([x for q, _, x in rows if q["answerable"]], [x for q, _, x in rows if not q["answerable"]])
        print(f"Seuil reranker : {tr:.3f} (exactitude {ar:.0%} sur la calibration)")
        text = re.sub(r"(rerank:(?:.|\n)*?abstain_threshold: )[0-9.]+", rf"\g<1>{tr:.3f}", text, count=1)
    if args.write:
        (config.ROOT / "config.yaml").write_text(text, encoding="utf-8")
        print("config.yaml mis à jour.")


if __name__ == "__main__":
    main()
