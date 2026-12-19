"""Cherche les passages qui contiennent TOUS les motifs donnés (regex, insensible à la casse).

Sert à annoter les passages attendus du jeu de test SANS passer par le système évalué.
Usage : python -m eval.find_gold "PEA" "150 000"
"""
import json
import re
import sys

from src import config


def find(patterns: list[str], chunks: list[dict] | None = None) -> list[dict]:
    if chunks is None:
        with open(config.path("chunks"), encoding="utf-8") as f:
            chunks = [json.loads(l) for l in f]
    regs = [re.compile(p, re.I) for p in patterns]
    return [c for c in chunks if all(r.search(c["text"]) for r in regs)]


if __name__ == "__main__":
    for c in find(sys.argv[1:]):
        print(c["chunk_id"])
