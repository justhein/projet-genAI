#!/usr/bin/env bash
# Relance toute l'évaluation, dans l'ordre, une configuration à la fois (latences comparables).
# Usage : bash eval/run_all.sh [--from-level2]
set -euo pipefail
cd "$(dirname "$0")/.."
PY=".venv/bin/python -u"
export HF_HUB_OFFLINE=1

if [[ "${1:-}" != "--from-level2" ]]; then
  $PY -m eval.run --level 0
  $PY -m eval.run --level 1
  $PY -m eval.run --level 2
fi
$PY -m eval.run --level 2 --types multi_step --seeds 1 2 3 --temperature 0.3
$PY -m eval.run --level 3 --variant rerank
$PY -m eval.run --level 3 --variant rerank --types multi_step --seeds 1 2 3 --temperature 0.3
$PY -m eval.run --level 3 --variant crag
$PY -m eval.run --level 3 --variant crag --types multi_step --seeds 1 2 3 --temperature 0.3
# Effet du reranking et de CRAG sur le RAG seul (niveau 1), pour isoler la recherche
$PY -m eval.run --level 1 --variant rerank
$PY -m eval.run --level 1 --variant crag
$PY -m eval.eval
