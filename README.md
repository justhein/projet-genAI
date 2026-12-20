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
python -m eval.freeze                 # vérifie que le jeu de test n'a pas changé depuis son gel
python -m pytest -q tests             # moteur fiscal, sources des paramètres, outils, métriques

# Calibration des seuils d'abstention (questions à part, hors jeu de test)
python -m eval.calibrate --write

# Évaluation complète, une configuration à la fois (environ 1 h 30) : une ligne par essai dans eval/results.csv
bash eval/run_all.sh
# ou un seul niveau, par exemple :
python -m eval.run --level 3 --variant rerank
python -m eval.run --level 2 --types multi_step --seeds 1 2 3 --temperature 0.3   # pass^3

# Tous les chiffres du rapport, recalculés depuis results.csv (quelques secondes)
python -m eval.eval                   # → report/results_table.md, report/case_by_case.md, report/errors/
python report/build_pdf.py            # → report/rapport.pdf
```

Démo interactive : `python -m src.cli --level 2`. Elle demande une confirmation avant `save_simulation`, qui écrit dans `outputs/recap/`.

## Résultats

| Mesure | N0 | N1 | N2 | N3a | N3b |
|---|---|---|---|---|---|
| Exactitude « dans les docs » (20) | 10 % | 85 % | 55 % | 65 % | 65 % |
| pass^3 multi-étapes (10) | — | — | 20 % | 20 % | 20 % |
| Abstentions correctes (5) | 5/5 | 5/5 | 4/5 | 4/5 | 4/5 |
| Recall@5 | — | 1,00 | 1,00 | 1,00 | 1,00 |
| Tokens par demande | 520 | 1 508 | 4 342 | 4 986 | 4 995 |

Le RAG apporte l'essentiel : +75 points sur les cas « dans les documents ». Le reranking ajoute 10 points. Avec un modèle 7B, l'agent reste limité par des appels d'outils peu fiables, et CRAG n'apporte rien. Les détails sont dans les documents suivants :

- [report/rapport.md](report/rapport.md) : le rapport ;
- [report/results_table.md](report/results_table.md) : le tableau complet, variantes comprises ;
- [report/case_by_case.md](report/case_by_case.md) : la comparaison cas par cas ;
- [report/analyse_erreurs.md](report/analyse_erreurs.md) : 5 erreurs commentées par niveau ;
- [report/audit_notation.md](report/audit_notation.md) : l'audit manuel de la notation.

## Données

La date de référence est figée au 19 décembre 2026 (`config.yaml`). Le corpus ne contient aucune donnée personnelle.

| Source | Ce qui est gardé | Licence |
|---|---|---|
| BOFiP-Impôts, publications en vigueur ([data.economie.gouv.fr](https://data.economie.gouv.fr/explore/dataset/bofip-vigueur/)) | série RPPM : revenus de capitaux mobiliers (dont PEA et assurance-vie) et plus-values mobilières | Licence Ouverte 2.0 |
| Fiches service-public.gouv.fr, flux XML v3.5 de la DILA ([data.gouv.fr](https://www.data.gouv.fr/datasets/fiches-pratiques-et-ressources-de-service-public-gouv-fr-particuliers)) | thème Argent : épargne, prélèvements sociaux, fiscalité des placements | Licence Ouverte 2.0, mention DILA |
| Code général des impôts, base LEGI de la DILA ([echanges.dila.gouv.fr](https://echanges.dila.gouv.fr/OPENDATA/LEGI/)) | les 40 articles les plus cités par les documents ci-dessus | Licence Ouverte 2.0 |

Les tailles réelles sont affichées par `python -m src.ingest.build`.

## Protocole

- **Jeu de test** : [eval/testset.jsonl](eval/testset.jsonl), 40 cas (20 dans les documents, 10 multi-étapes, 5 sans réponse, 5 ambigus). Son contenu a été figé par une empreinte SHA-256 horodatée ([eval/testset_freeze.json](eval/testset_freeze.json), 19/12 à 19 h 29) avant le premier run du niveau 1 (20 h 07). `python -m eval.freeze` vérifie qu'il n'a pas changé. Les passages attendus sont annotés par motifs ([eval/annotate_gold.py](eval/annotate_gold.py)), sans passer par le système évalué.
- **Une seule variable à la fois** entre deux configurations. Le prompt système est le même à tous les niveaux ([src/prompts.py](src/prompts.py)).
- **Reproductibilité** : température 0 et graine 1 pour les runs principaux. Chaque essai est enregistré dans `eval/results.csv` avec son modèle, sa graine, sa température et sa date.
- **Règles de notation** : décrites dans [eval/metrics.py](eval/metrics.py) et auditées à la main sur 10 réponses ([report/audit_notation.md](report/audit_notation.md)).
- **Seuils d'abstention** : calibrés sur 12 questions à part ([eval/calibration.jsonl](eval/calibration.jsonl)), jamais sur le jeu de test.
- **Écarts au protocole** : ils sont déclarés dans le rapport (section 4). Il y en a trois : la correction de l'agent après un premier run raté, conservé dans `results.csv` ; l'élargissement de la détection d'abstention ; un essai relancé après une erreur technique d'Ollama.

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
