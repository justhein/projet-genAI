# Assistant épargne et fiscalité : rapport

Justin REAL et Raphaël ZRIBI · ECE Paris, Data & IA · IA générative, parcours Texte · décembre 2026

> Brouillon. Les sections marquées **[À COMPLÉTER]** attendent les résultats de `python -m eval.eval`. Tous les chiffres viennent de `report/results_table.md` et `report/case_by_case.md`.

## 1. Problème

Un particulier qui débute (étudiant, jeune actif) se pose des questions simples sur la fiscalité de son épargne : PEA, assurance-vie, livrets, compte-titres. Les réponses sont dispersées entre service-public.fr, le BOFiP et le CGI. Un LLM généraliste répond avec assurance, mais souvent avec un taux dépassé et sans source. En 2026, c'est particulièrement visible : les prélèvements sociaux sont passés de 17,2 % à 18,6 % pour la plupart des revenus de placement, mais pas pour l'assurance-vie. L'assistant doit citer le texte officiel, faire les calculs à la place de l'utilisateur, et savoir s'abstenir ou refuser le conseil personnalisé.

## 2. Données

Trois sources sous Licence Ouverte 2.0, figées au 19 décembre 2026 :
- BOFiP, série RPPM : **[N]** documents ;
- fiches service-public.gouv.fr du thème Argent : **[N]** fiches ;
- articles du CGI les plus cités : **[N]** articles.

Cela fait **[N]** passages d'environ 250 mots en moyenne. Le découpage suit les sections : titres HTML pour le BOFiP, blocs « Situation » et « Cas » pour service-public. Le chemin de section est ajouté en tête de chaque passage.

## 3. Système

- **N0** : `qwen2.5:7b-instruct` en local (Ollama, sans GPU, coût 0 €), avec un prompt système unique.
- **N1** : recherche hybride avec BM25 (écrit à la main), embeddings bge-m3 et fusion RRF (k = 60, écrite à la main). On garde le top 5, avec des citations [n]. L'assistant s'abstient sans appeler le LLM si le meilleur cosinus est sous un seuil calibré sur 12 questions à part.
- **N2** : boucle d'agent écrite à la main (6 étapes au plus) avec 4 outils. Le calcul fiscal est fait par un moteur déterministe dont chaque paramètre renvoie à un passage du corpus (vérifié par les tests). `save_simulation` demande une confirmation.
- **N3a** : N2 + reranking par cross-encoder `bge-reranker-v2-m3`.
- **N3b** : N3a + CRAG (reformulation et nouvelle recherche si le score du reranker est faible).

## 4. Protocole

Jeu de test de 40 cas, figé avant le niveau 1 (commit **[hash]**). Notation automatique (`eval/metrics.py`), vérifiée à la main sur 10 réponses : **[résultat de l'audit]**. Température 0, graine 1. Pour pass^3 : 3 graines à température 0,3. Une seule variable change entre deux configurations.

## 5. Résultats [À COMPLÉTER]

Coller `report/results_table.md`, puis commenter :
- l'apport de N1 sur N0 (exactitude, abstention) ;
- l'apport de N2 sur les cas multi-étapes ;
- l'effet du reranking et de CRAG, y compris s'il est nul ;
- le coût en tokens et en latence.

Comparaison cas par cas : `report/case_by_case.md`.

## 6. Analyse d'erreurs [À COMPLÉTER]

5 erreurs commentées par niveau, tirées de `report/errors/`.

## 7. Limites

- Modèle 7B : appels d'outils parfois mal formés et calcul mental fragile (d'où le moteur fiscal).
- Simplifications fiscales déclarées par le simulateur : option pour le barème non simulée, primes d'assurance-vie supposées versées après 2017, prélèvements sociaux supposés payés en une fois.
- Date figée : les réponses ne valent que pour le 19 décembre 2026.
- Notation automatique par motifs : elle peut accepter une réponse qui contient le bon chiffre dans un mauvais raisonnement.
- Corpus limité à la série RPPM du BOFiP : pas de crypto-actifs, d'immobilier ni de PER.

## 8. Usage des assistants IA

Claude Code (Anthropic) a servi à : **[À COMPLÉTER : par exemple squelette du code d'ingestion, boucle d'agent, rédaction du README ; préciser ce qui a été relu ou réécrit]**.
