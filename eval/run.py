"""Lance un niveau sur le jeu de test et ajoute une ligne par (cas, graine) dans eval/results.csv.

Aucune note n'est écrite ici : eval.py recalcule tout à partir des réponses brutes.

Exemples :
  python -m eval.run --level 0
  python -m eval.run --level 1 --variant rerank
  python -m eval.run --level 2 --types multi_step --seeds 1 2 3 --temperature 0.3   # pass^3
  python -m eval.run --level 2 --run-id <id>   # reprend un run interrompu
"""
import argparse
import csv
import json
import time
from datetime import datetime

from src import config
from src.levels.core import answer

FIELDS = ["run_id", "date", "level", "variant", "model", "seed", "temperature", "case_id", "case_type", "answer",
          "retrieved_ids", "all_retrieved_ids", "cited_ids", "tool_calls", "threshold_abstain", "top_score",
          "prompt_tokens", "completion_tokens", "latency_s", "llm_calls", "error"]


def load_cases(types=None, ids=None):
    cases = [json.loads(l) for l in open(config.path("testset"), encoding="utf-8") if l.strip()]
    if types:
        cases = [c for c in cases if c["type"] in types]
    if ids:
        cases = [c for c in cases if c["id"] in ids]
    return cases


def done_keys(run_id: str) -> set:
    path = config.path("results")
    if not path.exists():
        return set()
    with open(path, encoding="utf-8") as f:
        return {(r["case_id"], r["seed"]) for r in csv.DictReader(f) if r["run_id"] == run_id and not r["error"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", type=int, required=True)
    ap.add_argument("--variant", default="base", choices=["base", "rerank", "crag"])
    ap.add_argument("--seeds", type=int, nargs="+", default=None)
    ap.add_argument("--temperature", type=float, default=None)
    ap.add_argument("--types", nargs="+")
    ap.add_argument("--ids", nargs="+")
    ap.add_argument("--run-id")
    args = ap.parse_args()

    cfg = config.load()
    cfg["paths"]["recap_dir"] = "outputs/recap_eval"  # l'évaluation n'écrit pas dans le vrai récapitulatif
    variant = "rerank" if args.level == 3 and args.variant == "base" else args.variant
    seeds = args.seeds or [cfg["eval"]["seed"]]
    temperature = cfg["llm"]["temperature"] if args.temperature is None else args.temperature
    run_id = args.run_id or f"{datetime.now():%Y%m%d-%H%M%S}-L{args.level}-{variant}-t{temperature}"
    cases = load_cases(args.types, args.ids)
    skip = done_keys(run_id)

    path = config.path("results")
    new_file = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            w.writeheader()
        for seed in seeds:
            for c in cases:
                if (c["id"], str(seed)) in skip:
                    continue
                confirm = bool(c.get("confirm", False))
                t0 = time.perf_counter()
                try:
                    r = answer(c["question"], args.level, variant, seed, temperature, confirm_fn=lambda n, a: confirm)
                    err = ""
                except Exception as e:  # on garde la trace de l'échec, le cas comptera comme faux
                    r, err = {"answer": "", "latency_s": round(time.perf_counter() - t0, 2)}, f"{type(e).__name__}: {e}"
                row = {
                    "run_id": run_id, "date": datetime.now().isoformat(timespec="seconds"), "level": args.level,
                    "variant": variant, "model": cfg["llm"]["model"], "seed": seed, "temperature": temperature,
                    "case_id": c["id"], "case_type": c["type"], "answer": r.get("answer", ""),
                    "retrieved_ids": json.dumps(r.get("retrieved_ids", [])),
                    "all_retrieved_ids": json.dumps(r.get("all_retrieved_ids", [])),
                    "cited_ids": json.dumps(r.get("cited_ids", [])),
                    "tool_calls": json.dumps(r.get("tool_calls", []), ensure_ascii=False),
                    "threshold_abstain": r.get("threshold_abstain", False), "top_score": r.get("top_score", ""),
                    "prompt_tokens": r.get("prompt_tokens", 0), "completion_tokens": r.get("completion_tokens", 0),
                    "latency_s": r.get("latency_s", 0), "llm_calls": r.get("llm_calls", 0), "error": err,
                }
                w.writerow(row)
                f.flush()
                status = "ERREUR " + err if err else f"{row['latency_s']}s"
                print(f"[{run_id}] seed={seed} {c['id']:4} {status} | {row['answer'][:90]!r}")
    print(f"Terminé : {run_id}")


if __name__ == "__main__":
    main()
