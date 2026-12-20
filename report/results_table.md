# Résultats (recalculés par eval/eval.py)

Modèle : qwen2.5:7b-instruct, date de référence 2026-12-19.

| Mesure | N0 LLM seul | N1 RAG hybride | N1 + rerank | N1 + rerank + CRAG | N2 agent | N3a agent + rerank | N3b agent + rerank + CRAG |
|---|---|---|---|---|---|---|---|
| Exactitude « dans les docs » (20) | 10 % | 85 % | 95 % | 95 % | 55 % | 65 % | 65 % |
| Exactitude multi-étapes (10) | 10 % | 10 % | 20 % | 10 % | 20 % | 20 % | 20 % |
| pass^3 multi-étapes | — | — | — | — | 20 % | 20 % | 20 % |
| Abstentions correctes (5) | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 | 4/5 | 4/5 |
| Précisions demandées, ambigus (5) | 40 % | 0 % | 0 % | 0 % | 40 % | 40 % | 40 % |
| Exactitude globale (40) | 25 % | 57 % | 65 % | 62 % | 48 % | 52 % | 52 % |
| Fausses abstentions (docs) | 25 % | 10 % | 0 % | 0 % | 25 % | 15 % | 15 % |
| Recall@5 (docs) | — | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Cas « docs » avec recherche (base du Recall@5) | 0/20 | 20/20 | 20/20 | 20/20 | 13/20 | 13/20 | 13/20 |
| Règles retrouvées (multi) | — | 0.45 | 0.75 | 0.55 | 0.12 | 0.38 | 0.38 |
| Citations correctes | — | 92 % | 90 % | 90 % | 76 % | 75 % | 70 % |
| Réponses avec citation | — | 63 % | 73 % | 70 % | 40 % | 47 % | 50 % |
| Tokens / demande | 520 | 1508 | 2074 | 2534 | 4342 | 4986 | 4995 |
| Latence moyenne (s) | 5.0 | 4.2 | 6.1 | 6.8 | 11.1 | 12.4 | 12.3 |
| Latence médiane (s) | 2.5 | 3.6 | 5.4 | 4.1 | 9.0 | 11.0 | 10.9 |
