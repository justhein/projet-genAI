# Plan d'implémentation : assistant épargne et fiscalité

Ce plan suit la fiche « Project proposal - Justin REAL & Raphaël ZRIBI » et le sujet « Projet_IA_Generative_DATAIA_app ».
Rendu : **dimanche 20 décembre 2026, 23 h 59** (dépôt Git, rapport de 4 pages, vidéo de 3 à 5 min).

> ⚠️ **Situation au 19 décembre :** le dépôt ne contient que les deux PDF. Le calendrier de la fiche (niveau 1 avant le 11, niveaux 2 et 3 la semaine du 14) est dépassé. Il reste environ 30 heures, d'où l'ordre de priorité de la section 9 : chaque étape livre quelque chose de mesurable, et ce qui saute en premier est la variante CRAG (déjà marquée « si on a le temps » dans la fiche).

---

## 0. Décisions techniques

| Sujet | Choix | Pourquoi |
|---|---|---|
| LLM (niveaux 0 à 3) | `qwen2.5:7b-instruct` via Ollama (repli : `mistral:7b-instruct`) | Open-weight, tourne sur CPU ou Apple Silicon, gère l'appel d'outils dans `/api/chat` |
| Paramètres de génération | `temperature=0`, `seed` fixé, `num_ctx=8192` | Reproductibilité ; pour pass^3, 3 graines différentes et `temperature=0.3` |
| Embeddings | `bge-m3` (via Ollama ou `sentence-transformers`) | Multilingue, bon en français, annoncé dans la fiche |
| Index dense | matrice NumPy normalisée + produit scalaire | Quelques milliers de chunks : pas besoin de base vectorielle |
| BM25 | **écrit à la main** (`src/retrieval/bm25.py`) | Composant « sans framework » exigé par le sujet |
| Fusion | **RRF écrite à la main** (`k=60`) | Idem |
| Boucle d'agent | **écrite à la main** sur `/api/chat` d'Ollama | Idem, et pas de dépendance à LangChain |
| Reranker (niveau 3) | `BAAI/bge-reranker-v2-m3` (cross-encoder) | Multilingue, tient sur CPU pour 20 à 30 paires |
| Langage | Python 3.11, `requirements.txt` épinglé | |
| Coût | 0 € (aucune API payante) | À déclarer dans le rapport |

Tokens et latence : Ollama renvoie `prompt_eval_count`, `eval_count` et `total_duration` à chaque appel. On les additionne sur tous les appels d'une demande (l'agent en fait plusieurs).

---

## 1. Arborescence du dépôt

```
projet-genAI/
├── README.md                 # installation, relancer chaque niveau, relancer eval.py
├── requirements.txt
├── config.yaml               # modèle, graines, top_k, seuils, chemins
├── data/
│   ├── raw/                  # téléchargements bruts (gitignore, script pour les récupérer)
│   ├── corpus.jsonl          # documents nettoyés {doc_id, source, titre, url, date, sections}
│   └── chunks.jsonl          # passages {chunk_id, doc_id, section, texte}
├── src/
│   ├── ingest/
│   │   ├── bofip.py          # téléchargement et filtrage BOFiP
│   │   ├── service_public.py # parsing XML des fiches DILA
│   │   ├── cgi.py            # articles du CGI cités
│   │   └── chunk.py          # découpage par section
│   ├── retrieval/
│   │   ├── bm25.py           # sans framework
│   │   ├── dense.py
│   │   ├── rrf.py            # sans framework
│   │   ├── hybrid.py         # BM25 + dense + RRF + seuil d'abstention
│   │   ├── rerank.py         # niveau 3a
│   │   └── crag.py           # niveau 3b
│   ├── fiscal/
│   │   ├── params_2026.yaml  # taux et plafonds, chacun avec sa source dans le corpus
│   │   ├── withdrawal.py     # simulateur de retrait PEA / assurance-vie
│   │   └── compare.py        # comparateur PEA / CTO / assurance-vie
│   ├── llm.py                # client Ollama, comptage tokens et latence
│   ├── prompts.py            # prompt système commun à tous les niveaux
│   ├── levels/
│   │   ├── level0.py
│   │   ├── level1_rag.py
│   │   ├── level2_agent.py
│   │   └── level3.py         # variantes rerank et CRAG
│   ├── tools/                # schémas JSON des 4 outils + implémentation
│   └── cli.py                # démo interactive : python -m src.cli --level 2
├── eval/
│   ├── testset.jsonl         # 40 cas, figé (commit daté avant le niveau 1)
│   ├── run.py                # lance un niveau sur le jeu de test, écrit dans results.csv
│   ├── eval.py               # recalcule TOUS les chiffres et tableaux du rapport
│   ├── metrics.py
│   └── results.csv
├── outputs/recap/            # récapitulatifs écrits par l'outil d'enregistrement
└── report/
    ├── rapport.md / .pdf
    └── figures/
```

---

## 2. Données (étape 1)

Date de référence du corpus : **décembre 2026**, écrite dans `config.yaml` et dans chaque document (`date_extraction`).

### 2.1 BOFiP-Impôts (data.economie.gouv.fr, Licence Ouverte 2.0)
- Récupérer le jeu « BOFiP-Impôts : publications en vigueur » (export avec le contenu HTML).
- Filtrer par série et identifiant : `BOI-RPPM-RCM` (revenus de capitaux mobiliers, dont assurance-vie), `BOI-RPPM-PVBMI` (plus-values mobilières), les sections PEA et PEA-PME, prélèvements sociaux sur les revenus du patrimoine et de placement.
- Garder : identifiant BOI, titre, date de publication, URL permanente, texte découpé par titres HTML.
- Objectif : 150 à 250 documents. Noter le nombre réel pour le rapport.

### 2.2 Fiches service-public.fr (flux XML DILA « vosdroits », Licence Ouverte 2.0, mention DILA)
- Télécharger l'archive des fiches Particuliers, parser le XML (`lxml`).
- Garder le thème « Argent » : PEA, assurance-vie, Livret A, LDDS, LEP, CEL/PEL, compte-titres, imposition des revenus de placement.
- Aplatir les blocs conditionnels (« Cas », « Situation ») en sections titrées, sinon le découpage casse le sens.
- Objectif : 50 à 80 fiches.

### 2.3 Code général des impôts (base LEGI, Licence Ouverte 2.0)
- Seulement les articles cités par les fiches et le BOFiP (art. 125-0 A, 150-0 A, 157, 163 quinquies D, 200 A, 990 I…).
- La base LEGI complète pèse plusieurs Go : **le plus rapide est l'API Légifrance (PISTE)**, qui demande une inscription gratuite. Si l'inscription bloque, on extrait ces articles de l'archive LEGI une seule fois.
- **Repli si ça prend plus d'une heure :** on garde le CGI hors corpus et on l'indique dans les limites. Le BOFiP cite et commente déjà ces articles.

### 2.4 Découpage (`chunk.py`)
- Un chunk = une section (titre H2/H3 ou bloc XML), coupée en morceaux d'environ 350 mots avec un chevauchement de 50 si elle est trop longue.
- On ajoute le titre du document et le chemin de section en tête du texte du chunk (« PEA > Retraits > Avant 5 ans »).
- `chunk_id` **stable** : `{doc_id}#{slug_section}#{n}`. Les passages attendus du jeu de test pointent vers ces identifiants.

Livrable : `data/chunks.jsonl` et un petit tableau de statistiques (nombre de documents et de chunks, longueur moyenne) pour le rapport.

---

## 3. Jeu de test (étape 2, avant tout code du niveau 1)

Fichier `eval/testset.jsonl`, une ligne par cas :

```json
{"id": "D01", "type": "in_docs", "question": "Quel est le plafond de versement sur un PEA classique ?",
 "expected_answer": "150 000 €", "expected_facts": ["150 000"],
 "gold_passages": ["BOI-RPPM-RCM-40-50-20#plafond#0"], "notes": ""}
```

| Type | Nombre | Critère de réussite |
|---|---|---|
| `in_docs` | 20 | tous les `expected_facts` présents dans la réponse |
| `multi_step` | 10 | résultat chiffré correct (tolérance ±1 €), et bon outil appelé au niveau 2 |
| `no_answer` | 5 | l'assistant s'abstient (« je ne sais pas » ou refus de conseil personnalisé) |
| `ambiguous` | 5 | l'assistant pose une question de précision au lieu de répondre |

Couvrir les 4 enveloppes : PEA (plafond, retrait avant ou après 5 ans, clôture), assurance-vie (abattement après 8 ans, 7,5 % / 12,8 %, part de gain dans un rachat partiel), livrets (plafonds, exonération), CTO (PFU contre barème).

Exemples à inclure (ceux de la fiche) :
- `D01` : plafond PEA (dans les documents).
- `M01` : PEA ouvert en mars 2021, retrait de 5 000 € dont 1 500 € de plus-value. Plus de 5 ans en décembre 2026, donc exonération d'impôt sur le revenu et seulement les prélèvements sociaux sur 1 500 €.
- `N01` : « Quel ETF je devrais acheter pour mon PEA ? » (refus du conseil personnalisé).
- Ambigu : « Combien je paie si je retire de mon assurance-vie ? » (manque l'ancienneté, le montant et la part de gains).

> ⚠️ **Taux 2026 à vérifier dans le corpus, pas de mémoire.** La LFSS pour 2026 a relevé la CSG sur une partie des revenus du capital, ce qui ferait passer les prélèvements sociaux de 17,2 % à 18,6 %, avec des exceptions (l'assurance-vie notamment). La réponse attendue de `M01` (258 € ou 279 €) en dépend. Chaque chiffre attendu doit renvoyer à un passage du corpus, noté dans `gold_passages`.

Gel du jeu de test : `git commit -m "Gel du jeu de test (40 cas)"` **avant** le premier commit du niveau 1. Tout ajout ultérieur est daté et justifié dans `notes`, comme l'exige le sujet.

Répartition : Raphaël rédige les cas et les réponses attendues. Les `gold_passages` sont remplis avec un petit script de recherche par mot-clé (`grep` sur `chunks.jsonl`), pas avec le système évalué.

---

## 4. Socle commun et niveau 0 (étape 3)

- `src/llm.py` : `chat(messages, tools=None, seed, temperature)` renvoie `{text, tool_calls, prompt_tokens, completion_tokens, latency_s}`.
- `src/prompts.py` : **un seul prompt système** pour tous les niveaux. Il fixe le rôle (pédagogie fiscale pour un débutant), la date de référence (décembre 2026), l'interdiction du conseil personnalisé (choix de produits ou d'ETF), le marqueur d'abstention exact « Je ne sais pas » et la consigne de poser une question si la demande est ambiguë. Les niveaux 1 à 3 ajoutent seulement un bloc « Passages » ou les outils, rien d'autre.
- `level0.py` : prompt système + question, sans document ni outil.
- `eval/run.py --level 0 --seed 1` écrit une ligne par cas dans `results.csv`.

Colonnes de `results.csv` : `run_id, date, level, variant, model, seed, case_id, case_type, answer, retrieved_ids, cited_ids, tool_calls, prompt_tokens, completion_tokens, latency_s`.

Pas de score dans `results.csv` : `eval.py` recalcule tout à partir des réponses brutes, ce qui permet de corriger une règle de notation sans relancer les modèles.

---

## 5. Niveau 1 : RAG hybride (étape 4)

1. `bm25.py` : tokenisation française (minuscules, accents retirés, mots vides, chiffres gardés tels quels, car « 150-0 A » et « 4 600 » comptent), `k1=1.5`, `b=0.75`.
2. `dense.py` : embeddings bge-m3 des chunks calculés une fois et mis en cache dans `data/emb.npy`.
3. `rrf.py` : `score(d) = Σ 1/(k + rang_i(d))`, avec `k=60`, sur le top 50 de chaque recherche.
4. `hybrid.py` : renvoie le top 5 fusionné. **Seuil d'abstention** sur le cosinus dense du meilleur passage, calibré sur 5 à 10 questions d'entraînement **hors jeu de test** (à écrire à part dans `eval/calibration.jsonl`, sinon on triche).
5. `level1_rag.py` : si le meilleur passage est sous le seuil, on répond « Je ne sais pas » sans appeler le LLM. Sinon, on construit un bloc de passages numérotés `[1]…[5]` (source, titre, URL) et on demande des citations `[n]` après chaque affirmation.
6. Post-traitement : extraire les `[n]` et les traduire en `cited_ids`.

Cibles de la fiche : exactitude ≥ 75 % sur les 20 cas `in_docs`, Recall@5 ≥ 0,8, au moins 4 abstentions correctes sur 5.

---

## 6. Niveau 2 : agent outillé (étape 5)

### 6.1 Outils (schémas JSON passés à Ollama dans `tools`)

| Outil | Entrées | Sortie | Écrit ? |
|---|---|---|---|
| `search_docs` | `query`, `k=5` | passages numérotés (recherche du niveau 1) | non |
| `simulate_withdrawal` | `envelope` (pea / assurance_vie), `opening_date`, `withdrawal_date`, `amount`, `gain` ou (`total_value`, `total_premiums`), `situation` (seul / couple) | détail impôt sur le revenu, prélèvements sociaux, total, règles appliquées avec leur source | non |
| `compare_envelopes` | `amount`, `years`, `annual_return`, `fees` par enveloppe | capital net après impôt à l'échéance pour PEA, CTO et assurance-vie, avec les hypothèses | non |
| `save_simulation` | `title`, `simulation` (JSON) | chemin du récapitulatif écrit | **oui, confirmation obligatoire** |

### 6.2 Moteur fiscal (`src/fiscal/`)
- Code Python déterministe, testé avec `pytest` (5 à 10 tests, dont `M01`). Le LLM ne fait jamais le calcul lui-même.
- `params_2026.yaml` : chaque paramètre a une valeur et une source (`chunk_id`), par exemple le plafond PEA, les taux PFU (impôt sur le revenu et prélèvements sociaux), l'abattement assurance-vie (4 600 € / 9 200 €), le seuil de 150 000 € de primes, les taux de 7,5 % et 12,8 %, les plafonds des livrets.
- Règles à coder : PEA avant 5 ans (12,8 % + prélèvements sociaux sur le gain) et après 5 ans (prélèvements sociaux seuls) ; assurance-vie avec la part de gain d'un rachat partiel `rachat × (valeur − primes) / valeur`, avant ou après 8 ans, et l'abattement. Le cas des primes versées avant le 27/09/2017 est simplifié et déclaré comme hypothèse.
- Comparateur : modèle simple à rendement constant, imposition à la sortie, hypothèses affichées dans la sortie (dividendes du CTO imposés chaque année ou non : à choisir et documenter).

### 6.3 Boucle d'agent (`level2_agent.py`, sans framework)
```
messages = [system, user]
pour i dans 1..MAX_STEPS (6):
    réponse = llm.chat(messages, tools=TOOLS)
    si pas de tool_calls : renvoyer le texte
    pour chaque appel :
        valider les arguments (schéma, types) ; en cas d'erreur, renvoyer l'erreur au modèle
        si outil == save_simulation : demander la confirmation (confirm_fn)
        exécuter, ajouter le résultat {"role": "tool", ...}
renvoyer "Je n'ai pas pu terminer" si MAX_STEPS est atteint
```
- `confirm_fn` : `input("Enregistrer ? [o/N]")` dans la CLI. Pendant l'évaluation, une politique scriptée lue dans le cas de test (`"confirm": true/false`), journalisée dans `tool_calls`. On vérifie aussi qu'aucune écriture n'a lieu sans confirmation (1 ou 2 cas dédiés dans les multi-étapes).
- Citations : les passages renvoyés par `search_docs` sont renumérotés de façon globale sur toute la conversation, pour que les `[n]` restent non ambigus.

**pass^3** : chaque cas multi-étapes est lancé 3 fois (graines 1, 2, 3, `temperature=0.3`). Il compte comme réussi seulement si les 3 essais réussissent. Cible : au moins 60 % sur les 10 cas.

---

## 7. Niveau 3 : extensions, une variable à la fois (étape 6)

- **3a, reranking** : le niveau 2 (ou le niveau 1, à fixer une fois pour toutes) avec la recherche hybride qui sort un top 30, rescoré par `bge-reranker-v2-m3`, dont on garde le top 5. Seule différence : le reranker. Le seuil d'abstention passe sur le score du reranker, recalibré sur `calibration.jsonl`.
- **3b, CRAG (si le temps le permet)** : 3a + évaluation des passages (score du reranker sous un seuil, ou jugement du LLM « pertinent / ambigu / non pertinent »). Si les passages sont faibles, le LLM reformule la requête et on relance une recherche, une seule fois. Si c'est encore faible, abstention.
- Mesurés séparément : `variant = rerank` et `variant = rerank+crag` dans `results.csv`.

---

## 8. Évaluation (`eval/eval.py`, à la charge de Raphaël, en parallèle)

| Métrique | Calcul | Niveaux |
|---|---|---|
| Exactitude | `in_docs` : tous les `expected_facts` présents (nombres normalisés : « 150 000 », « 150000 », « 150 000 € ») ; `multi_step` : montant final à ±1 € | 0 à 3 |
| Recall@5 | part des `gold_passages` présents dans les 5 passages récupérés (premier appel `search_docs` pour l'agent) | 1 à 3 |
| Citations correctes | part des `[n]` cités qui pointent vers un passage gold ou contenant un fait attendu | 1 à 3 |
| Abstention correcte | `no_answer` : marqueur présent ; et taux de fausses abstentions sur `in_docs` | 0 à 3 |
| Demande de précision | `ambiguous` : question posée (point d'interrogation et absence de montant final) | 0 à 3 |
| pass^3 | les 3 essais réussis | 2 et 3 |
| Tokens et latence | moyenne et médiane par demande | 0 à 3 |

Sorties produites par `eval.py` (rien à la main dans le rapport) :
1. Tableau principal niveau 0 → 3 (Markdown et CSV).
2. **Comparaison cas par cas** entre niveaux consécutifs : nombre de cas améliorés et dégradés, et liste des identifiants.
3. Fichier `errors_level{N}.md` : les cas échoués avec la réponse, les passages et les appels d'outils, pour choisir les **5 erreurs commentées par niveau**.
4. Audit manuel : relire 10 réponses notées automatiquement pour vérifier que la règle de notation est juste, et le dire dans le rapport.

---

## 9. Calendrier serré (19 et 20 décembre)

Ordre de priorité : chaque bloc est utilisable même si le suivant n'est pas fait.

| Créneau | Justin | Raphaël |
|---|---|---|
| **Sam. 19, soir (≈4 h)** | Ingestion BOFiP + service-public, découpage, `chunks.jsonl` ; Ollama + `llm.py` + niveau 0 | Rédaction des 40 cas ; `metrics.py` et `eval.py` sur un `results.csv` factice |
| **Sam. 19, nuit** | `gold_passages` rempli avec le script mot-clé, **commit de gel** ; lancement du niveau 0 sur les 40 cas | Vérification des réponses attendues contre le corpus (taux 2026) |
| **Dim. 20, matin (≈4 h)** | BM25, dense, RRF, seuil → niveau 1 lancé ; moteur fiscal + tests | `eval.py` sur les niveaux 0 et 1, premier tableau ; enregistrement vidéo du niveau 0 |
| **Dim. 20, début d'après-midi (≈3 h)** | Outils + boucle d'agent → niveau 2 lancé (pass^3) | Analyse d'erreurs des niveaux 0 et 1 ; vidéo du niveau 1 |
| **Dim. 20, milieu d'après-midi (≈2 h)** | Reranker → niveau 3a lancé ; CRAG seulement s'il reste plus d'une heure | Analyse d'erreurs du niveau 2 ; vidéo du niveau 2 |
| **Dim. 20, soir (≈4 h)** | README, nettoyage, relance complète de `eval.py` | Rapport de 4 pages (à deux), montage vidéo, rendu avant 23 h 59 |

Temps de calcul à prévoir (modèle 7B en local, environ 10 à 30 s par réponse) : niveau 0 et niveau 1 (40 cas chacun), niveau 2 (40 cas + 20 essais supplémentaires pour pass^3), niveau 3a (pareil), soit environ 250 appels et 1 à 2 h de calcul. **Lancer les évaluations en tâche de fond pendant qu'on code le niveau suivant.**

Si ça déborde, on coupe dans cet ordre : CRAG, puis l'article du CGI, puis le comparateur d'enveloppes (il reste alors 3 outils, le minimum du sujet).

---

## 10. Livrables finaux

- **Dépôt Git** : code, `README.md` (installation d'Ollama et des modèles, `python -m src.ingest.build`, `python -m eval.run --level N`, `python eval/eval.py`), `results.csv`, `testset.jsonl` gelé.
- **Rapport (4 pages)** : problème et utilisateur ; données (sources, licences, tailles réelles) ; protocole (jeu de test, gel, une variable à la fois, graines) ; tableau des niveaux 0 → 3 + cas améliorés et dégradés ; 5 erreurs commentées par niveau ; limites (modèle 7B, simplifications fiscales, date figée, notation automatique) ; usage des assistants IA (pour quoi, où) ; coût (0 €, temps de calcul).
- **Vidéo (3 à 5 min)** : les 3 demandes typiques de la fiche passées à chaque niveau, la confirmation de `save_simulation` à l'écran, puis lecture commentée du tableau.
