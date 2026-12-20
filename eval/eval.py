"""Recalcule TOUS les chiffres du rapport à partir de eval/results.csv et eval/testset.jsonl.

Sorties :
  report/results_table.md   tableau principal niveau 0 → 3 (+ variantes)
  report/case_by_case.md    cas améliorés / dégradés entre configurations successives
  report/errors/<config>.md cas échoués, avec réponse, passages et outils, pour l'analyse d'erreurs
  report/results_summary.json

Pour chaque configuration (niveau, variante), on prend le run le plus récent à température 0 (graine 1) ;
pass^3 utilise le run le plus récent à la température de pass^3 avec les graines 1, 2, 3.
Usage : python -m eval.eval [--run-ids id1 id2 ...]
"""
import argparse
import csv
import json
import statistics
from collections import defaultdict

from src import config
from eval import metrics

ORDER = [("0", "base"), ("1", "base"), ("1", "rerank"), ("1", "crag"), ("2", "base"), ("3", "rerank"), ("3", "crag")]
LABEL = {("0", "base"): "N0 LLM seul", ("1", "base"): "N1 RAG hybride", ("1", "rerank"): "N1 + rerank",
         ("1", "crag"): "N1 + rerank + CRAG", ("2", "base"): "N2 agent", ("3", "rerank"): "N3a agent + rerank",
         ("3", "crag"): "N3b agent + rerank + CRAG"}
CHAIN = [(("0", "base"), ("1", "base")), (("1", "base"), ("2", "base")), (("2", "base"), ("3", "rerank")),
         (("3", "rerank"), ("3", "crag")), (("1", "base"), ("1", "rerank")), (("1", "rerank"), ("1", "crag"))]


def pct(x):
    return "—" if x is None else f"{100 * x:.0f} %"


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def load():
    cases = {c["id"]: c for c in (json.loads(l) for l in open(config.path("testset"), encoding="utf-8") if l.strip())}
    with open(config.path("results"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    chunk_text = {}
    with open(config.path("chunks"), encoding="utf-8") as f:
        for line in f:
            c = json.loads(line)
            chunk_text[c["chunk_id"]] = c["text"]
    return cases, rows, chunk_text


def pick_runs(rows, run_ids=None):
    cfg = config.load()
    t0, tp = float(cfg["llm"]["temperature"]), float(cfg["eval"]["pass_temperature"])
    # Une ligne en erreur technique (ex. HTTP 500 d'Ollama) est ignorée si le même essai a été relancé avec succès.
    retried = {(r["run_id"], r["case_id"], r["seed"]) for r in rows if not r["error"]}
    by_run = defaultdict(list)
    for r in rows:
        if run_ids and r["run_id"] not in run_ids:
            continue
        if r["error"] and (r["run_id"], r["case_id"], r["seed"]) in retried:
            continue
        by_run[r["run_id"]].append(r)
    main, passk = {}, {}
    for rid, rs in sorted(by_run.items(), key=lambda kv: max(r["date"] for r in kv[1])):
        key = (rs[0]["level"], rs[0]["variant"])
        temp = float(rs[0]["temperature"])
        if temp == t0 and any(r["seed"] == str(cfg["eval"]["seed"]) for r in rs):
            main[key] = [r for r in rs if r["seed"] == str(cfg["eval"]["seed"])]
        if temp == tp and len({r["seed"] for r in rs}) >= 3:
            passk[key] = rs
    return main, passk


def score_config(rows, cases, chunk_text):
    per_case = {}
    by_type = defaultdict(list)
    recall_docs, recall_multi, cit_prec, cited_any = [], [], [], []
    false_abstain = []
    for r in rows:
        c = cases.get(r["case_id"])
        if not c:
            continue
        ok = metrics.is_correct(c, r)
        per_case[c["id"]] = ok
        by_type[c["type"]].append(ok)
        rec = metrics.recall_at_k(c, r)
        if rec is not None:
            (recall_docs if c["type"] == "in_docs" else recall_multi).append(rec)
        if c["type"] in ("in_docs", "multi_step"):
            cp = metrics.citation_precision(c, r, chunk_text)
            if cp is not None:
                cit_prec.append(cp)
            if r["level"] != "0":
                cited_any.append(bool(json.loads(r["cited_ids"] or "[]")))
        if c["type"] == "in_docs":
            false_abstain.append(metrics.is_abstain(r["answer"]))
    n_abst = sum(by_type["no_answer"])
    lat = [float(r["latency_s"] or 0) for r in rows]
    tok = [int(r["prompt_tokens"] or 0) + int(r["completion_tokens"] or 0) for r in rows]
    return {
        "n": len(rows),
        "acc_in_docs": mean(by_type["in_docs"]), "acc_multi": mean(by_type["multi_step"]),
        "acc_no_answer": mean(by_type["no_answer"]), "acc_ambiguous": mean(by_type["ambiguous"]),
        "acc_all": mean([v for vs in by_type.values() for v in vs]),
        "abstentions_ok": f"{n_abst}/{len(by_type['no_answer'])}",
        "false_abstention_in_docs": mean(false_abstain),
        "recall5_in_docs": mean(recall_docs), "recall5_n": f"{len(recall_docs)}/{len(by_type['in_docs'])}",
        "recall_rules_multi": mean(recall_multi),
        "citation_precision": mean(cit_prec), "answers_with_citation": mean(cited_any),
        "tokens_mean": statistics.mean(tok) if tok else None, "latency_mean_s": statistics.mean(lat) if lat else None,
        "latency_median_s": statistics.median(lat) if lat else None,
        "per_case": per_case,
    }


def pass_k(rows, cases):
    by_case = defaultdict(list)
    for r in rows:
        c = cases.get(r["case_id"])
        if c and c["type"] == "multi_step":
            by_case[c["id"]].append(metrics.is_correct(c, r))
    if not by_case:
        return None, None, {}
    passk = {cid: all(v) and len(v) >= 3 for cid, v in by_case.items()}
    pass1 = mean([x for v in by_case.values() for x in v])
    return mean(list(passk.values())), pass1, passk


def write_errors(key, rows, cases, chunk_text, per_case):
    out = config.ROOT / "report" / "errors"
    out.mkdir(parents=True, exist_ok=True)
    lines = [f"# Erreurs : {LABEL.get(key, key)}\n"]
    for r in rows:
        if per_case.get(r["case_id"], True):
            continue
        c = cases[r["case_id"]]
        lines.append(f"## {c['id']} ({c['type']})\n\n**Question :** {c['question']}\n\n**Attendu :** {c['expected_answer']}\n")
        lines.append(f"**Réponse :**\n\n> " + (r["answer"] or "(vide)").replace("\n", "\n> ") + "\n")
        ret = json.loads(r["retrieved_ids"] or "[]")
        if ret:
            gold = set(c.get("gold_passages", []))
            lines.append("**Passages récupérés (top 5) :** " + ", ".join(f"`{i}`" + (" ✅" if i in gold else "") for i in ret[:5]) + "\n")
        tools = json.loads(r["tool_calls"] or "[]")
        if tools:
            lines.append("**Outils :** " + "; ".join(f"{t['name']}({json.dumps(t.get('args'), ensure_ascii=False)[:150]})" for t in tools) + "\n")
        if r.get("error"):
            lines.append(f"**Erreur d'exécution :** {r['error']}\n")
        lines.append("**Commentaire :** _à rédiger_\n")
    (out / f"L{key[0]}_{key[1]}.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-ids", nargs="+")
    args = ap.parse_args()
    cases, rows, chunk_text = load()
    main_runs, pass_runs = pick_runs(rows, args.run_ids)
    report = config.ROOT / "report"
    report.mkdir(exist_ok=True)

    scores = {}
    for key in ORDER:
        if key in main_runs:
            scores[key] = score_config(main_runs[key], cases, chunk_text)
            write_errors(key, main_runs[key], cases, chunk_text, scores[key]["per_case"])
        if key in pass_runs:
            p3, p1, per = pass_k(pass_runs[key], cases)
            scores.setdefault(key, {})["pass3"] = p3
            scores[key]["pass1_mean"] = p1
            scores[key]["pass3_per_case"] = per

    cols = [("Exactitude « dans les docs » (20)", "acc_in_docs", pct), ("Exactitude multi-étapes (10)", "acc_multi", pct),
            ("pass^3 multi-étapes", "pass3", pct), ("Abstentions correctes (5)", "abstentions_ok", str),
            ("Précisions demandées, ambigus (5)", "acc_ambiguous", pct), ("Exactitude globale (40)", "acc_all", pct),
            ("Fausses abstentions (docs)", "false_abstention_in_docs", pct), ("Recall@5 (docs)", "recall5_in_docs", lambda x: "—" if x is None else f"{x:.2f}"),
            ("Cas « docs » avec recherche (base du Recall@5)", "recall5_n", str),
            ("Règles retrouvées (multi)", "recall_rules_multi", lambda x: "—" if x is None else f"{x:.2f}"),
            ("Citations correctes", "citation_precision", pct), ("Réponses avec citation", "answers_with_citation", pct),
            ("Tokens / demande", "tokens_mean", lambda x: "—" if x is None else f"{x:.0f}"),
            ("Latence moyenne (s)", "latency_mean_s", lambda x: "—" if x is None else f"{x:.1f}"),
            ("Latence médiane (s)", "latency_median_s", lambda x: "—" if x is None else f"{x:.1f}")]
    keys = [k for k in ORDER if k in scores]
    md = ["# Résultats (recalculés par eval/eval.py)\n", f"Modèle : {config.load()['llm']['model']}, date de référence {config.load()['reference_date']}.\n",
          "| Mesure | " + " | ".join(LABEL[k] for k in keys) + " |", "|---|" + "---|" * len(keys)]
    for title, field, fmt in cols:
        md.append(f"| {title} | " + " | ".join(fmt(scores[k].get(field)) if scores[k].get(field) is not None else "—" for k in keys) + " |")
    (report / "results_table.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))

    cb = ["# Comparaison cas par cas\n"]
    for a, b in CHAIN:
        if a in scores and b in scores and "per_case" in scores[a] and "per_case" in scores[b]:
            pa, pb = scores[a]["per_case"], scores[b]["per_case"]
            common = sorted(set(pa) & set(pb))
            up = [c for c in common if not pa[c] and pb[c]]
            down = [c for c in common if pa[c] and not pb[c]]
            cb.append(f"## {LABEL[a]} → {LABEL[b]}\n\n- Améliorés ({len(up)}) : {', '.join(up) or '—'}\n"
                      f"- Dégradés ({len(down)}) : {', '.join(down) or '—'}\n"
                      f"- Inchangés : {len(common) - len(up) - len(down)}\n")
    (report / "case_by_case.md").write_text("\n".join(cb), encoding="utf-8")
    print("\n" + "\n".join(cb))

    summary = {LABEL[k]: {f: v for f, v in s.items()} for k, s in scores.items()}
    (report / "results_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8")


if __name__ == "__main__":
    main()
