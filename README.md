# Assistant épargne et fiscalité

Projet d'IA générative (parcours Texte), par Justin REAL et Raphaël ZRIBI (ECE Paris, Data & IA).

L'assistant répond aux questions d'un débutant sur la fiscalité de son épargne : PEA, assurance-vie, livrets réglementés et compte-titres. Il cite les textes officiels, fait les calculs avec un moteur fiscal déterministe, et sait répondre « je ne sais pas » ou refuser le conseil personnalisé. Le système est construit en quatre niveaux, tous mesurés avec le même protocole.

| Niveau | Ce qui change par rapport au précédent |
|---|---|
| 0 · LLM seul | `qwen2.5:7b-instruct` (Ollama, local), même prompt système partout |
| 1 · RAG | recherche hybride BM25 + dense (bge-m3) fusionnée par RRF, passages numérotés, citations `[n]`, seuil d'abstention |
| 2 · Agent | boucle d'agent avec 4 outils : `search_docs`, `simulate_withdrawal`, `compare_envelopes`, `save_simulation` (avec confirmation) |
| 3a · Reranking | niveau 2 + cross-encoder `bge-reranker-v2-m3` sur les 30 meilleurs candidats |
| 3b · CRAG | niveau 3a + reformulation et nouvelle recherche quand les passages sont jugés faibles |

Composants écrits sans framework : BM25 ([src/retrieval/bm25.py](src/retrieval/bm25.py)), fusion RRF ([src/retrieval/rrf.py](src/retrieval/rrf.py)), boucle d'agent ([src/levels/core.py](src/levels/core.py)) et métriques ([eval/metrics.py](eval/metrics.py)).

## Installation

Il faut un Mac ou un PC sans GPU, environ 8 Go de RAM libre et environ 7 Go de disque pour les modèles.

```bash
# 1. Ollama et les modèles
brew install ollama            # ou https://ollama.com/download
ollama serve &                 # laisser tourner
ollama pull qwen2.5:7b-instruct
ollama pull bge-m3

# 2. Environnement Python
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Relancer tout le projet

```bash
# Données : téléchargement des sources, découpage, passages
python -m src.ingest.build            # ajouter --no-cgi pour ne pas télécharger la base LEGI (1,2 Go)
python -m eval.annotate_gold          # passages attendus du jeu de test (recherche par motifs)
python -m pytest -q tests             # moteur fiscal, sources des paramètres, métriques

# Calibration des seuils d'abstention (questions à part, hors jeu de test)
python -m eval.calibrate --write

# Évaluation : une ligne par essai dans eval/results.csv
python -m eval.run --level 0
python -m eval.run --level 1
python -m eval.run --level 2
python -m eval.run --level 3 --variant rerank
python -m eval.run --level 3 --variant crag
# pass^3 sur les 10 cas multi-étapes (3 graines, température 0,3)
for L in "2 base" "3 rerank" "3 crag"; do set -- $L; python -m eval.run --level $1 --variant $2 --types multi_step --seeds 1 2 3 --temperature 0.3; done

# Tous les chiffres du rapport
python -m eval.eval                   # → report/results_table.md, report/case_by_case.md, report/errors/
```

Démo interactive : `python -m src.cli --level 2`. Elle demande une confirmation avant `save_simulation`, qui écrit dans `outputs/recap/`.

## Données

La date de référence est figée au 19 décembre 2026 (`config.yaml`). Le corpus ne contient aucune donnée personnelle.

| Source | Ce qui est gardé | Licence |
|---|---|---|
| BOFiP-Impôts, publications en vigueur ([data.economie.gouv.fr](https://data.economie.gouv.fr/explore/dataset/bofip-vigueur/)) | série RPPM : revenus de capitaux mobiliers (dont PEA et assurance-vie) et plus-values mobilières | Licence Ouverte 2.0 |
| Fiches service-public.gouv.fr, flux XML v3.5 de la DILA ([data.gouv.fr](https://www.data.gouv.fr/datasets/fiches-pratiques-et-ressources-de-service-public-gouv-fr-particuliers)) | thème Argent : épargne, prélèvements sociaux, fiscalité des placements | Licence Ouverte 2.0, mention DILA |
| Code général des impôts, base LEGI de la DILA ([echanges.dila.gouv.fr](https://echanges.dila.gouv.fr/OPENDATA/LEGI/)) | les 40 articles les plus cités par les documents ci-dessus | Licence Ouverte 2.0 |

Les tailles réelles sont affichées par `python -m src.ingest.build`.

## Protocole

- **Jeu de test** : [eval/testset.jsonl](eval/testset.jsonl), 40 cas (20 dans les documents, 10 multi-étapes, 5 sans réponse, 5 ambigus). Il est figé dans un commit daté avant la première exécution du niveau 1. Les passages attendus sont annotés par motifs ([eval/annotate_gold.py](eval/annotate_gold.py)), sans passer par le système évalué.
- **Une seule variable à la fois** entre deux configurations. Le prompt système est le même à tous les niveaux ([src/prompts.py](src/prompts.py)).
- **Reproductibilité** : température 0 et graine 1 pour les runs principaux. Chaque essai est enregistré dans `eval/results.csv` avec son modèle, sa graine, sa température et sa date.
- **Règles de notation** : décrites dans [eval/metrics.py](eval/metrics.py).

## Arborescence

```
src/ingest/      téléchargement et découpage des trois sources
src/retrieval/   BM25, dense, RRF, recherche hybride, reranking, CRAG
src/fiscal/      moteur fiscal et paramètres 2026 (chacun relié à son passage source)
src/tools/       les 4 outils de l'agent
src/levels/      niveaux 0 à 3
eval/            jeu de test, calibration, run.py, metrics.py, eval.py, results.csv
report/          tableaux générés, analyse d'erreurs, rapport
```
