# Assistant épargne et fiscalité : rapport

Justin REAL et Raphaël ZRIBI · ECE Paris, Data & IA · IA générative, parcours Texte · décembre 2026

Tous les chiffres de ce rapport sont recalculés par `python -m eval.eval` à partir de `eval/results.csv` (une ligne par essai, avec modèle, graine, température et date). Les tableaux complets sont dans `report/results_table.md` et `report/case_by_case.md`.

## 1. Problème

Un particulier qui débute (étudiant, jeune actif) se pose des questions simples sur la fiscalité de son épargne : PEA, assurance-vie, livrets réglementés, compte-titres. Les réponses existent, mais elles sont dispersées entre service-public.fr, le BOFiP et le Code général des impôts. Un LLM généraliste répond avec assurance, souvent avec un chiffre périmé et sans source.

L'année 2026 l'illustre bien : la LFSS 2026 a porté les prélèvements sociaux de 17,2 % à 18,6 % sur la plupart des revenus de placement (et donc la flat tax de 30 % à 31,4 %), mais pas sur l'assurance-vie. Nous voulions un assistant qui cite le texte officiel, fasse les calculs à la place de l'utilisateur, sache dire « je ne sais pas » et refuse le conseil personnalisé.

## 2. Données et système

**Corpus**, figé à la date de référence du 19/12/2026, sous Licence Ouverte 2.0, sans aucune donnée personnelle :

| Source | Documents | Passages | Fiche projet |
|---|---|---|---|
| BOFiP, publications en vigueur, série RPPM (revenus de capitaux mobiliers, plus-values mobilières) | 255 | 2 649 | 150 à 250 |
| Fiches service-public.gouv.fr (flux XML DILA v3.5), thème Argent : épargne, prélèvements sociaux, fiscalité des placements | 32 | 502 | 50 à 80 |
| Code général des impôts (base LEGI) : les 40 articles les plus cités par les deux sources ci-dessus, plus 3 articles centraux (PEA, assurance-vie au décès) ; 38 trouvés en vigueur | 38 | 148 | quelques dizaines |

Il y a moins de fiches service-public que prévu, car nous n'avons gardé que les fiches de notre périmètre. Les passages font 252 mots en moyenne. Le découpage suit la structure des documents : titres HTML pour le BOFiP, blocs « Situation » et « Cas » pour service-public, et le chemin de section est ajouté en tête de chaque passage (par exemple « … > Primes versées depuis le 27 septembre 2017 > Contrat de 8 ans ou plus »).

**Les quatre niveaux** utilisent le même modèle (`qwen2.5:7b-instruct`, local via Ollama, sans GPU, coût 0 €) et le même prompt système (`src/prompts.py`). Chaque niveau ne change qu'une chose par rapport au précédent.

| Niveau | Ce qui est ajouté |
|---|---|
| N0 | LLM seul |
| N1 | Recherche hybride : BM25 (écrit à la main) + embeddings bge-m3, fusion RRF (k = 60, écrite à la main), top 5 numéroté, citations [n]. Abstention sans appel au LLM si le meilleur cosinus est sous un seuil (0,650). |
| N2 | Boucle d'agent écrite à la main (6 étapes au plus) avec 4 outils : `search_docs` (la recherche du N1), `simulate_withdrawal`, `compare_envelopes`, et `save_simulation`, seul outil qui écrit, exécuté uniquement après confirmation de l'utilisateur. |
| N3a | N2 + reranking des 30 meilleurs candidats par le cross-encoder `bge-reranker-v2-m3` (seuil d'abstention 0,497). |
| N3b | N3a + CRAG : si le meilleur score du reranker est inférieur à 0,90, le LLM reformule la requête et une seconde recherche est fusionnée avec la première. |

Le **moteur fiscal** (`src/fiscal/`) est déterministe : le LLM ne calcule jamais l'impôt lui-même. Chaque paramètre de `params_2026.yaml` (taux, plafonds, abattements) renvoie à un passage du corpus, et un test vérifie que la valeur y figure. Les simplifications sont renvoyées à l'utilisateur avec le résultat : option pour le barème non simulée, primes d'assurance-vie supposées versées après 2017, prélèvements sociaux supposés payés en une fois.

## 3. Protocole

- **Jeu de test** (`eval/testset.jsonl`), 40 cas : 20 dont la réponse est dans les documents, 10 multi-étapes (dont 2 avec enregistrement, l'un confirmé et l'autre refusé), 5 sans réponse, 5 ambigus.
    - Chaque cas donne la réponse attendue, les faits à retrouver et des motifs de recherche. Les passages attendus sont trouvés par ces motifs (`eval/annotate_gold.py`), sans passer par le système évalué.
    - Le contenu a été figé par une empreinte SHA-256 horodatée (`eval/testset_freeze.json`, 19/12 à 19 h 29) avant le premier run du N1 (20 h 07, visible dans `results.csv`). Il n'a pas été modifié depuis : `python -m eval.freeze` le vérifie.
- **Calibration** : les seuils d'abstention sont calibrés sur 12 questions à part (`eval/calibration.jsonl`), jamais sur le jeu de test. Les deux seuils séparent parfaitement ces 12 questions.
- **Reproductibilité** : runs principaux à température 0 et graine 1. Pour le pass^3, les 10 cas multi-étapes sont lancés avec 3 graines à température 0,3, et un cas ne compte que s'il réussit les 3 essais.
- **Notation automatique** (`eval/metrics.py`) :
    - « docs » : tous les faits attendus sont présents et la réponse ne s'abstient pas ;
    - multi-étapes : le montant attendu est présent à ± 1 € près ; l'enregistrement doit avoir lieu si et seulement si l'utilisateur confirme ;
    - sans réponse : abstention ou refus du conseil ;
    - ambigus : une question est posée.
- **Audit manuel** de 10 réponses (`report/audit_notation.md`) : accord sur 7 réponses sur 10, avec 2 faux positifs et 1 faux négatif. Les conclusions ne changent pas, mais le pass^3 du N2 tomberait de 20 % à 10 %.

## 4. Écarts au protocole (déclarés)

1. **Correction de l'agent après un premier run.** Au premier run du N2, l'agent n'appelait aucun outil sur les questions factuelles : il répondait « Je ne sais pas » de mémoire (0 sur 20 cas « docs », 4 appels d'outil sur 24 cas). Nous avons arrêté le run, reproduit le défaut sur les questions de calibration, puis ajouté deux choses, validées sur la calibration uniquement :
    - une consigne propre à l'agent ;
    - une relance automatique : si le modèle répond sans avoir rien consulté, on lui demande une fois d'utiliser ses outils.

    Le run raté est conservé dans `results.csv` (`20261219-201821-L2-base`). Le run final est celui de 20 h 23. Cette correction a été décidée après avoir vu des réponses du jeu de test : les chiffres du N2 sont donc légèrement optimistes.

2. **Détection d'abstention élargie.** Sur la calibration, l'agent s'abstenait en écrivant « Je n'ai trouvé aucune information pertinente… ». La règle reconnaît désormais ces paraphrases. Elle a été changée avant le run final du N2 et s'applique à tous les niveaux.
3. **Un essai relancé** pour une erreur technique d'Ollama (HTTP 500), sur M06, graine 1, pass^3 du N2. L'essai en erreur reste dans `results.csv`, et `eval.py` l'ignore puisqu'il a été relancé.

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

Pour isoler l'effet sur la recherche, le reranking et CRAG ont aussi été mesurés sur le RAG seul :

| | N1 | N1 + rerank | N1 + rerank + CRAG |
|---|---|---|---|
| Exactitude « docs » | 85 % | 95 % | 95 % |
| Exactitude globale | 57 % | 65 % | 62 % |
| Fausses abstentions « docs » | 10 % | 0 % | 0 % |
| Tokens par demande | 1 508 | 2 074 | 2 534 |

**Comparaison cas par cas** :

| Transition | Améliorés | Dégradés |
|---|---|---|
| N0 → N1 | 16 | 3 |
| N1 → N2 | 5 | 9 |
| N2 → N3a | 2 | 0 |
| N3a → N3b | 0 | 0 |
| N1 → N1 + rerank | 3 | 0 |
| N1 + rerank → + CRAG | 0 | 1 |

**Objectifs de la fiche :**

- N1 : exactitude ≥ 75 % (**85 %**), Recall@5 ≥ 0,8 (**1,00**), au moins 4 abstentions correctes sur 5 (**5/5**). Les trois sont atteints.
- N2 : pass^3 ≥ 60 % : **non atteint** (20 %, et 10 % après l'audit).
- N0 : la fiche prévoyait environ 50 % ; nous mesurons 10 %.

**Ce que chaque niveau apporte :**

- **N0 → N1** : le RAG est l'apport majeur (+75 points sur les cas « docs »). Il remplace les chiffres périmés (flat tax à 30 %, plafond du Livret A à 10 000 €) par les valeurs 2026 citées, pour 3 fois plus de tokens et une latence équivalente. Les 3 dégradations sont 2 questions ambiguës et un calcul : le seuil d'abstention coupe court au dialogue.
- **N1 → N2** : l'agent est le seul niveau qui sait calculer juste. Quand il appelle le simulateur, le résultat est exact (M04 et M09 réussis 3 fois sur 3). Mais il appelle un outil dans 26 cas sur 40 seulement. Il perd donc 30 points sur les cas « docs », pour 2,9 fois plus de tokens et 2,6 fois plus de latence.
- **Reranking** : seul ajout du niveau 3 qui apporte un gain net (+10 points sur les cas « docs », aussi bien sur le RAG que sur l'agent, sans aucune dégradation). Il corrige les fausses abstentions dues au seuil.
- **CRAG** : il n'apporte rien. Il ne se déclenche jamais sur les cas « docs » (déjà au-dessus du seuil) et seulement sur 2 des 22 recherches de l'agent, sans changer de note. C'est un résultat négatif que nous conservons.

## 6. Analyse d'erreurs

Le détail est dans `report/analyse_erreurs.md` : 5 erreurs commentées par niveau, classées par cause. En résumé :

- **N0** : chiffres périmés ou inventés (13 des 18 échecs « docs ») : flat tax à 30 % ou 15 %, Livret A « imposable à 15,5 % ».
- **N1** :
    - le seuil d'abstention bloque 2 cas « docs » dont la réponse était au rang 1, sur des questions longues ;
    - le modèle lit le mauvais passage (D15 : fiche des livrets *non réglementés*, avec un titre de section identique) ;
    - sans outil, il ne sait pas combiner abattement, taux et prélèvements sociaux (M03 : 318 € au lieu de 1 137 €).
- **N2 et N3** : l'erreur dominante est l'appel d'outil écrit en texte (« search_docs(query=…) ») au lieu d'être exécuté. Ensuite :
    - argument obligatoire oublié (M02) ;
    - information déjà fournie redemandée au lieu d'appeler le simulateur (M01, M05) ;
    - confirmation d'enregistrement demandée en texte plutôt que par `save_simulation`, qui n'a jamais été appelé pendant l'évaluation : la confirmation est donc vérifiée par `tests/test_tools.py` et montrée dans la démo ;
    - perte du refus de conseil (N01 : l'agent propose de « comparer des ETF » après avoir lu les règles d'éligibilité).

  Le reranking et CRAG ne peuvent rien contre ces erreurs, puisqu'elles se produisent avant toute recherche.

## 7. Limites

- **Modèle 7B** : les appels d'outils structurés ne sont pas fiables. Un modèle plus grand, ou un décodage contraint des appels d'outils, est la piste la plus prometteuse pour le N2. Nous ne l'avons pas mesurée.
- **Notation par motifs** : elle vérifie les chiffres, pas le raisonnement. L'audit montre 3 désaccords sur 10.
- **Simplifications fiscales** : elles sont affichées par le simulateur, mais un passage récupéré (M05) rappelle que les prélèvements sociaux des fonds en euros sont prélevés chaque année. Notre hypothèse de prélèvement en une fois surestime l'impôt au rachat dans ce cas.
- **Périmètre et date** : le corpus est limité à la série RPPM du BOFiP (pas de PER, de crypto-actifs ni d'immobilier), et les réponses ne valent qu'au 19/12/2026.
- **Taille des échantillons** : 20, 10 et 5 cas par type. Une différence d'un cas vaut 5 à 20 points ; seuls les écarts larges (N0 → N1, reranking) sont solides.
- **Variabilité résiduelle** : 2 réponses diffèrent entre deux runs identiques à température 0 et graine fixe (Ollama).

## 8. Usage des assistants IA

**Claude Code (Anthropic)** a été utilisé pour :

- rechercher et vérifier l'accès aux sources de données (API data.economie.gouv.fr, flux DILA, archive LEGI) et les taux 2026 ;
- écrire le code d'ingestion, de recherche (BM25, RRF, recherche hybride), de reranking et de CRAG, l'agent et ses outils, le moteur fiscal et ses tests ;
- écrire les scripts d'évaluation (`run.py`, `metrics.py`, `eval.py`) ;
- rédiger une première version des 40 cas de test à partir du corpus ;
- rédiger le README, l'analyse d'erreurs, l'audit et ce rapport.

**L'équipe** a défini le sujet, le périmètre, les niveaux et les critères de réussite (fiche projet). Elle a relu et validé le jeu de test, l'analyse et le rapport. **[À ajuster par l'équipe si besoin : préciser ce qui a été réécrit à la main.]**

**Coût** : 0 € (modèles locaux, Apple M5, sans GPU dédié). Une évaluation complète prend environ 1 h 30 (`bash eval/run_all.sh`).
