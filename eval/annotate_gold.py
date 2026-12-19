"""Remplit gold_passages dans eval/testset.jsonl à partir de gold_patterns (recherche par motifs, sans le système).

Chaque groupe de motifs est une condition ET ; un passage est « gold » s'il satisfait au moins un groupe.
Pour les cas multi-étapes, chaque groupe correspond à une règle nécessaire (gold_groups).
À relancer si le découpage change (les chunk_id changent), jamais après avoir vu les résultats.
"""
import json

from src import config
from eval.find_gold import find


def main():
    with open(config.path("chunks"), encoding="utf-8") as f:
        chunks = [json.loads(l) for l in f]
    path = config.path("testset")
    cases = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    for c in cases:
        groups = [[x["chunk_id"] for x in find(g, chunks)] for g in c.get("gold_patterns", [])]
        c["gold_groups"] = groups
        c["gold_passages"] = sorted({i for g in groups for i in g})
        empty = [g for g, ids in zip(c.get("gold_patterns", []), groups) if not ids]
        print(f"{c['id']}: {len(c['gold_passages'])} passages gold" + (f"  ⚠️ groupe vide {empty}" if empty else ""))
    with open(path, "w", encoding="utf-8") as f:
        for c in cases:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
