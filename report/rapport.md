# Assistant épargne et fiscalité : rapport de projet

Justin REAL et Raphaël ZRIBI · ECE Paris, Data & IA · IA générative, parcours Texte · décembre 2026

**Dépôt Git (code, README, données d'évaluation) :** [https://github.com/justhein/projet-genAI](https://github.com/justhein/projet-genAI)

Tous les chiffres de ce rapport sont recalculés par `python -m eval.eval` à partir de `eval/results.csv`, qui contient une ligne par essai (modèle, graine, température, date). Les tableaux complets sont dans `report/results_table.md` et `report/case_by_case.md`.

## 1. Le problème qu'on a voulu traiter

On est nous-mêmes en train de se poser les questions que se pose un étudiant ou un jeune actif qui commence à épargner : est-ce que les intérêts du Livret A sont imposables, combien je paie si je retire de l'argent de mon PEA, quel est l'intérêt de l'assurance-vie… Les réponses existent, mais elles sont éparpillées entre service-public.fr, le BOFiP et le Code général des impôts, et ces textes ne sont pas faciles à lire. Quand on pose ces questions à un chatbot généraliste, il répond avec assurance, souvent avec un chiffre faux ou dépassé, et sans source.

2026 en est un bon exemple : la LFSS 2026 a fait passer les prélèvements sociaux de 17,2 % à 18,6 % sur la plupart des revenus de placement (la flat tax passe donc de 30 % à 31,4 %), mais pas sur l'assurance-vie. Un modèle entraîné avant ce changement ne peut pas le savoir. Notre objectif : un assistant qui cite le texte officiel, fait les calculs à la place de l'utilisateur, sait dire « je ne sais pas » et refuse de donner un conseil d'investissement personnalisé.

## 2. Données et système

**Corpus.** On l'a figé à la date du 19/12/2026. Toutes les sources sont publiques (Licence Ouverte 2.0) et ne contiennent aucune donnée personnelle.

| Source | Documents | Passages | Prévu dans la fiche |
|---|---|---|---|
| BOFiP en vigueur, série RPPM (revenus de capitaux mobiliers, plus-values mobilières) | 255 | 2 649 | 150 à 250 |
| Fiches service-public.gouv.fr (flux XML DILA v3.5), thème épargne et fiscalité des placements | 32 | 502 | 50 à 80 |
| Code général des impôts (base LEGI) : les 40 articles les plus cités par les deux sources ci-dessus, plus 3 articles centraux (PEA, assurance-vie au décès) ; 38 étaient en vigueur | 38 | 148 | quelques dizaines |

On a gardé moins de fiches service-public que prévu, parce qu'on a retiré celles qui sortaient de notre périmètre. Les passages font 252 mots en moyenne. Plutôt que de couper le texte à l'aveugle, on suit la structure des documents (titres pour le BOFiP, blocs « Situation » et « Cas » pour service-public) et on ajoute le chemin de section en tête de chaque passage, par exemple « … > Primes versées depuis le 27 septembre 2017 > Contrat de 8 ans ou plus ». Sans ça, un passage comme « le taux est de 7,5 % » ne dit pas à quel contrat il s'applique.

**Les quatre niveaux** utilisent tous le même modèle (`qwen2.5:7b-instruct`, en local avec Ollama, sans GPU, donc gratuit) et le même prompt système (`src/prompts.py`). On ne change qu'une chose d'un niveau à l'autre, pour pouvoir attribuer chaque différence à un seul changement.

| Niveau | Ce qu'on ajoute |
|---|---|
| N0 | Le LLM seul. |
| N1 | Recherche hybride : BM25 (codé par nous) + embeddings bge-m3, fusionnés par RRF (k = 60, codé par nous). Les 5 meilleurs passages sont numérotés et le modèle doit citer [n]. Si le meilleur cosinus est sous un seuil (0,650), on répond « je ne sais pas » sans même appeler le LLM. |
| N2 | Une boucle d'agent (codée par nous, 6 étapes maximum) avec 4 outils : `search_docs` (la recherche du N1), `simulate_withdrawal`, `compare_envelopes` et `save_simulation`. Ce dernier est le seul qui écrit quelque chose ; il ne s'exécute qu'après confirmation de l'utilisateur. |
| N3a | N2 + reranking des 30 meilleurs candidats par le cross-encoder `bge-reranker-v2-m3` (seuil d'abstention 0,497). |
| N3b | N3a + CRAG : si le meilleur score du reranker est sous 0,90, le LLM reformule la requête et on fusionne une seconde recherche avec la première. |

**Le moteur fiscal** (`src/fiscal/`) est déterministe : on ne laisse jamais le LLM calculer l'impôt lui-même. Chaque paramètre de `params_2026.yaml` (taux, plafonds, abattements) pointe vers un passage du corpus, et un test vérifie que la valeur y figure bien. Le simulateur affiche aussi ses simplifications : pas d'option pour le barème, primes d'assurance-vie supposées versées après 2017, prélèvements sociaux supposés payés en une fois.

## 3. Protocole

- **Jeu de test** (`eval/testset.jsonl`), 40 cas : 20 dont la réponse est dans les documents, 10 multi-étapes (dont 2 avec enregistrement : un confirmé, un refusé), 5 sans réponse, 5 ambigus.
    - Pour chaque cas, on a écrit la réponse attendue, les faits à retrouver et des motifs de recherche. Les passages attendus sont retrouvés avec ces motifs (`eval/annotate_gold.py`), sans passer par notre système, pour ne pas l'évaluer avec ses propres résultats.
    - On a figé le jeu de test avec une empreinte SHA-256 horodatée (`eval/testset_freeze.json`, 19/12 à 19 h 29) avant le premier run du N1 (20 h 07, visible dans `results.csv`). Il n'a pas bougé depuis, ce que vérifie `python -m eval.freeze`.
- **Calibration** : on a réglé les seuils d'abstention sur 12 questions à part (`eval/calibration.jsonl`), jamais sur le jeu de test. Les deux seuils séparent parfaitement ces 12 questions.
- **Reproductibilité** : les runs principaux sont à température 0 et graine 1. Pour le pass^3, on relance les 10 cas multi-étapes avec 3 graines à température 0,3 ; un cas ne compte que s'il réussit les 3 fois.
- **Notation automatique** (`eval/metrics.py`) :
    - cas « docs » : tous les faits attendus sont présents et la réponse ne s'abstient pas ;
    - multi-étapes : le montant attendu est présent à ± 1 € près, et l'enregistrement a lieu si et seulement si l'utilisateur confirme ;
    - sans réponse : abstention ou refus du conseil ;
    - ambigus : l'assistant pose une question.
- **Audit manuel** : on a relu 10 réponses à la main (`report/audit_notation.md`). On est d'accord avec la note automatique sur 7 réponses sur 10 (2 faux positifs, 1 faux négatif). Ça ne change pas nos conclusions, mais le pass^3 du N2 tomberait de 20 % à 10 %.

## 4. Ce qu'on a changé en cours de route

On préfère le dire clairement, car ces trois points s'écartent du protocole prévu.

1. **On a corrigé l'agent après un premier run raté.** Au premier run du N2, l'agent n'appelait aucun outil sur les questions factuelles : il répondait « Je ne sais pas » de mémoire (0 cas « docs » sur 20, 4 appels d'outil en 24 cas). On a arrêté le run, reproduit le problème sur les questions de calibration, puis ajouté deux choses, testées uniquement sur la calibration :
    - une consigne propre à l'agent ;
    - une relance automatique : si le modèle répond sans avoir rien consulté, on lui demande une fois d'utiliser ses outils.

    Le run raté est conservé dans `results.csv` (`20261219-201821-L2-base`) ; le run final est celui de 20 h 23. Comme on avait vu des réponses du jeu de test avant de corriger, les chiffres du N2 sont sans doute un peu optimistes.

2. **On a élargi la détection d'abstention.** Sur la calibration, l'agent s'abstenait avec des phrases comme « Je n'ai trouvé aucune information pertinente… », que notre règle ne reconnaissait pas. On l'a modifiée avant le run final du N2, et elle s'applique à tous les niveaux.
3. **On a relancé un essai** qui avait planté à cause d'une erreur d'Ollama (HTTP 500), sur M06, graine 1, pass^3 du N2. L'essai en erreur reste dans `results.csv` et `eval.py` l'ignore puisqu'il a été relancé.

## 5. Résultats

| Mesure | N0 | N1 | N2 | N3a | N3b |
|---|---|---|---|---|---|
| Exactitude « dans les docs » (20) | 10 % | **85 %** | 55 % | 65 % | 65 % |
| Exactitude multi-étapes (10) | 10 % | 10 % | 20 % | 20 % | 20 % |
| pass^3 multi-étapes | — | — | 20 % | 20 % | 20 % |
| Abstentions correctes (sans réponse) | 5/5 | 5/5 | 4/5 | 4/5 | 4/5 |
| Précision demandée (ambigus) | 40 % | 0 % | 40 % | 40 % | 40 % |
| Exactitude globale (40) | 25 % | **57 %** | 48 % | 52 % | 52 % |
| Fausses abstentions (« docs ») | 25 % | 10 % | 25 % | 15 % | 15 % |
| Recall@5 (« docs », sur les cas avec recherche) | — | 1,00 (20/20) | 1,00 (13/20) | 1,00 (13/20) | 1,00 (13/20) |
| Citations correctes | — | 92 % | 76 % | 75 % | 70 % |
| Tokens par demande | 520 | 1 508 | 4 342 | 4 986 | 4 995 |
| Latence moyenne / médiane (s) | 5,0 / 2,5 | 4,2 / 3,6 | 11,1 / 9,0 | 12,4 / 11,0 | 12,3 / 10,9 |

Pour voir l'effet du reranking et de CRAG sur la recherche seule, sans les problèmes de l'agent, on les a aussi mesurés sur le RAG du N1 :

| | N1 | N1 + rerank | N1 + rerank + CRAG |
|---|---|---|---|
| Exactitude « docs » | 85 % | 95 % | 95 % |
| Exactitude globale | 57 % | 65 % | 62 % |
| Fausses abstentions « docs » | 10 % | 0 % | 0 % |
| Tokens par demande | 1 508 | 2 074 | 2 534 |

**Comparaison cas par cas :**

| Transition | Améliorés | Dégradés |
|---|---|---|
| N0 → N1 | 16 | 3 |
| N1 → N2 | 5 | 9 |
| N2 → N3a | 2 | 0 |
| N3a → N3b | 0 | 0 |
| N1 → N1 + rerank | 3 | 0 |
| N1 + rerank → + CRAG | 0 | 1 |

**Nos objectifs de départ :**

- N1 : exactitude ≥ 75 % (**85 %**), Recall@5 ≥ 0,8 (**1,00**), au moins 4 abstentions correctes sur 5 (**5/5**). Les trois sont atteints.
- N2 : pass^3 ≥ 60 % : **pas atteint** (20 %, et 10 % après notre audit).
- N0 : on pensait qu'il aurait environ 50 % ; il fait 10 %. On avait sous-estimé à quel point ses chiffres seraient dépassés.

**Ce qu'on retient de chaque niveau :**

- **N0 → N1** : c'est le RAG qui apporte le plus (+75 points sur les cas « docs »). Les chiffres dépassés du N0 (flat tax à 30 %, plafond du Livret A à 10 000 €) sont remplacés par les valeurs 2026, avec la source. Ça coûte 3 fois plus de tokens pour une latence équivalente. Les 3 cas dégradés sont 2 questions ambiguës et un calcul : le seuil d'abstention coupe court avant que le modèle puisse poser une question.
- **N1 → N2** : l'agent est le seul niveau qui calcule juste. Quand il appelle le simulateur, le résultat est exact (M04 et M09 réussis 3 fois sur 3). Le problème, c'est qu'il n'appelle un outil que dans 26 cas sur 40. Il perd donc 30 points sur les cas « docs », pour 2,9 fois plus de tokens et 2,6 fois plus de latence. C'est la grosse déception du projet.
- **Reranking** : le seul ajout du niveau 3 qui sert vraiment (+10 points sur les cas « docs », sur le RAG comme sur l'agent, sans aucun cas dégradé). Il supprime les fausses abstentions dues au seuil.
- **CRAG** : il n'apporte rien. Il ne se déclenche jamais sur les cas « docs », qui sont déjà au-dessus du seuil, et seulement sur 2 des 22 recherches de l'agent, sans changer la note. On garde ce résultat négatif plutôt que de le cacher.

## 6. Analyse d'erreurs

Le détail est dans `report/analyse_erreurs.md` : 5 erreurs commentées par niveau, classées par cause. Les principales :

- **N0** : des chiffres dépassés ou inventés (13 des 18 échecs « docs »), comme une flat tax à 30 % ou 15 %, ou un Livret A « imposable à 15,5 % ».
- **N1** :
    - le seuil d'abstention bloque 2 cas « docs » alors que la bonne réponse était au rang 1 ; ce sont des questions longues, dont le cosinus est plus bas ;
    - le modèle lit le mauvais passage (D15 : la fiche des livrets *non réglementés*, qui a un titre de section identique) ;
    - sans outil, il n'arrive pas à combiner abattement, taux et prélèvements sociaux (M03 : 318 € au lieu de 1 137 €).
- **N2 et N3** : l'erreur la plus fréquente est un appel d'outil écrit dans la réponse (« search_docs(query=…) ») au lieu d'être exécuté. Ensuite :
    - un argument obligatoire oublié (M02) ;
    - une information déjà donnée redemandée au lieu d'appeler le simulateur (M01, M05) ;
    - la confirmation d'enregistrement demandée en texte au lieu de passer par `save_simulation`, qui n'a jamais été appelé pendant l'évaluation. La confirmation est donc vérifiée par `tests/test_tools.py` et montrée dans la vidéo ;
    - le refus de conseil perdu (N01 : après avoir lu les règles d'éligibilité, l'agent propose de « comparer des ETF »).

  Le reranking et CRAG ne peuvent rien contre ces erreurs, puisqu'elles arrivent avant toute recherche.

## 7. Limites

- **Le modèle 7B** n'est pas fiable pour les appels d'outils structurés. Un modèle plus gros, ou un décodage contraint des appels d'outils, serait la première chose à essayer pour le N2. On ne l'a pas mesuré.
- **La notation par motifs** vérifie les chiffres, pas le raisonnement : notre audit trouve 3 désaccords sur 10.
- **Les simplifications fiscales** sont affichées par le simulateur, mais un passage récupéré (M05) rappelle que les prélèvements sociaux des fonds en euros sont prélevés chaque année. Dans ce cas, notre hypothèse d'un paiement en une fois surestime l'impôt au rachat.
- **Périmètre et date** : le corpus se limite à la série RPPM du BOFiP (pas de PER, de crypto-actifs ni d'immobilier), et les réponses ne valent qu'au 19/12/2026.
- **Petits échantillons** : 20, 10 et 5 cas par type. Un seul cas fait varier un score de 5 à 20 points ; seuls les gros écarts (N0 → N1, reranking) sont vraiment solides.
- **Variabilité** : 2 réponses changent entre deux runs identiques à température 0 et graine fixe (Ollama).

## 8. Usage des assistants IA

On a utilisé **Claude Code (Anthropic)** pour :

- chercher et vérifier l'accès aux sources (API data.economie.gouv.fr, flux DILA, archive LEGI) et les taux 2026 ;
- écrire le code d'ingestion, de recherche (BM25, RRF, recherche hybride), de reranking et de CRAG, l'agent et ses outils, le moteur fiscal et ses tests ;
- écrire les scripts d'évaluation (`run.py`, `metrics.py`, `eval.py`) ;
- rédiger une première version des 40 cas de test à partir du corpus ;
- rédiger le README, l'analyse d'erreurs, l'audit et ce rapport ;
- monter les images de la vidéo de démonstration à partir de sorties réelles du système (nous avons enregistré la voix).

**Notre part** : on a défini le sujet, le périmètre, les niveaux et les critères de réussite (fiche projet). On a piloté le travail (choix du modèle local, arbitrages de périmètre, décision de ne pas réajuster l'agent sur le jeu de test) et relu le jeu de test, l'analyse et le rapport. On n'a pas réécrit à la main le code et les textes produits par l'assistant : notre part porte sur la conception, les décisions et la vérification.

**Coût** : 0 € (modèles locaux sur un Apple M5, sans GPU dédié). Une évaluation complète prend environ 1 h 30 (`bash eval/run_all.sh`).
