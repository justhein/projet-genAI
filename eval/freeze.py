"""Empreinte du jeu de test : prouve que questions et réponses attendues n'ont pas changé après les résultats.

L'empreinte porte sur les champs de fond (pas sur gold_passages, recalculé mécaniquement si le découpage change).
  python -m eval.freeze          # vérifie l'empreinte enregistrée
  python -m eval.freeze --record # enregistre l'empreinte et la date (une seule fois, avant le niveau 1)
"""
import argparse
import hashlib
import json
from datetime import datetime

from src import config

FIELDS = ["id", "type", "question", "expected_answer", "expected_facts", "expected_value", "expected_value_2",
          "expected_tool", "confirm", "gold_patterns"]
FREEZE = config.ROOT / "eval" / "testset_freeze.json"


def digest() -> str:
    cases = [json.loads(l) for l in open(config.path("testset"), encoding="utf-8") if l.strip()]
    canon = [{k: c.get(k) for k in FIELDS} for c in cases]
    return hashlib.sha256(json.dumps(canon, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", action="store_true")
    args = ap.parse_args()
    h = digest()
    if args.record:
        if FREEZE.exists():
            raise SystemExit("Déjà figé : toute modification doit être datée et justifiée dans le champ notes.")
        FREEZE.write_text(json.dumps({"sha256": h, "date": datetime.now().isoformat(timespec="seconds"),
                                      "n_cases": sum(1 for l in open(config.path("testset")) if l.strip())}, indent=2))
        print("Jeu de test figé :", h)
    else:
        rec = json.loads(FREEZE.read_text())
        print("OK, inchangé depuis le", rec["date"] if rec["sha256"] == h else "⚠️ MODIFIÉ depuis le gel du " + rec["date"])


if __name__ == "__main__":
    main()
