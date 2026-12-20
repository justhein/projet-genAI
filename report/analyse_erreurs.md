# Analyse d'erreurs (5 erreurs commentées par niveau)

Les réponses complètes, les passages récupérés et les appels d'outils de chaque cas échoué sont dans `report/errors/<config>.md`, générés par `python -m eval.eval`. Chaque erreur est rangée dans une catégorie, pour que l'on puisse comparer les niveaux entre eux.

Catégories :
- **Connaissance périmée ou inventée** : le chiffre vient de la mémoire du modèle.
- **Seuil** : abstention décidée par le seuil de similarité alors que la réponse était disponible.
- **Lecture** : le bon passage est fourni, mais le modèle le contredit ou ne l'exploite pas.
- **Calcul** : erreur arithmétique ou mauvaise règle appliquée.
- **Outil** : l'agent n'appelle pas l'outil prévu, l'appelle mal, ou écrit l'appel en texte au lieu de l'exécuter.
- **Comportement** : la précision demandée, le refus de conseil ou l'enregistrement attendu ne se produit pas.

## Niveau 0 : LLM seul (exactitude « docs » 10 %)

1. **D06, plafond du Livret A.** Réponse : « 10 000 euros par an et par titulaire » ; attendu : 22 950 €, et il n'y a pas de notion « par an ». *Connaissance inventée* : le modèle mélange le plafond et un versement annuel.
2. **D15, Livret A imposable ?** Réponse : « Oui… impôt sur le revenu à taux réduit, généralement de 15,50 % ». *Connaissance inventée* : c'est l'inverse de la règle (exonération d'impôt et de prélèvements sociaux), avec un taux fabriqué.
3. **D16, taux de la flat tax en 2026.** Réponse : « 30 % » ; attendu : 31,4 %. *Connaissance périmée* : c'est exactement le risque décrit dans la fiche projet. Le modèle connaît le taux d'avant la LFSS 2026.
4. **M06, flat tax sur 1 000 € de plus-value.** Réponse : 15 % × 1 000 = 150 €. *Connaissance inventée et calcul faux* : le calcul est cohérent avec lui-même, mais il part d'un taux faux.
5. **M10, remplir un Livret A.** Réponse : 10 000 € à 0,50 %, soit 50 € ; attendu : 22 950 € à 1,7 %, soit 390,15 €. *Connaissance périmée* : le plafond et le taux sont tous deux faux.

**Bilan N0 :** 18 échecs sur 20 cas « dans les documents » : 13 réponses avec un chiffre faux ou daté, et 5 abstentions. Le prompt rend le modèle prudent, mais il reste peu fiable quand il répond.

## Niveau 1 : RAG hybride (85 %)

1. **D15, Livret A imposable ?** Réponse : « Oui, les intérêts du Livret A sont imposables [1] ». *Lecture* : le passage [1] porte sur les livrets bancaires *non réglementés* (fiche F34394) et sa section a le même titre. Les passages qui donnent la bonne réponse (exonération) étaient aux rangs 3 et 4. Le modèle a pris le premier passage sans vérifier de quel livret il parlait. C'est aussi la seule erreur « docs » qui subsiste après le reranking.
2. **D16, taux de la flat tax.** Abstention par seuil (cosinus 0,628 < 0,650), alors que le passage qui contient « 31,4 % » était au rang 1. *Seuil* : le seuil a été calibré sur des questions courtes, et une question longue et générale obtient un cosinus plus faible. Le reranking corrige ce cas.
3. **D18, dispense du prélèvement non libératoire.** Même mécanisme (abstention par seuil, 3 passages gold dans le top 5). *Seuil.* Corrigé par le reranking.
4. **M03, rachat d'assurance-vie de plus de 8 ans.** Les bons passages sont trouvés (abattement 4 600 €, 7,5 %), mais le modèle enchaîne trois règles contradictoires (7,5 % sur tout le gain, puis 12,8 %, puis une soustraction) et conclut à 318 € au lieu de 1 137 €. *Calcul* : sans moteur fiscal, un modèle 7B ne sait pas combiner un abattement, un taux et les prélèvements sociaux.
5. **A02 et A03, questions ambiguës.** Le RAG s'abstient au lieu de demander une précision. Pour A03, c'est le seuil (cosinus 0,646) ; pour A02, la demande de précision est formulée comme une abstention, ce qui en fait aussi une limite de la notation (voir l'audit). *Comportement* : 0/5 précisions demandées, contre 2/5 pour N0. Le seuil d'abstention coupe court à toute discussion.

**Bilan N1 :** le RAG corrige les connaissances périmées (+16 cas, −3). Les erreurs restantes viennent du seuil (14 abstentions par seuil sur 40 cas, dont 2 cas « docs ») et des calculs, que le niveau 1 ne sait pas faire (10 % sur les cas multi-étapes).

## Niveau 2 : agent outillé (55 % « docs », pass^3 20 %)

1. **D04 et D13, appels d'outils écrits en texte.** Réponse : « Je recherche donc… [1] search_docs(query="taux prélèvements sociaux 2026") ». *Outil* : le modèle *décrit* l'appel au lieu de produire un appel structuré, donc rien n'est exécuté. C'est l'erreur la plus fréquente : l'agent n'appelle un outil que dans 26 cas sur 40 (13 sur 20 pour les cas « docs »).
2. **M02, retrait de PEA de moins de 5 ans.** `simulate_withdrawal` est appelé sans `amount` (paramètre déclaré obligatoire), l'outil renvoie une erreur, et l'agent demande alors à l'utilisateur un montant qui figurait dans la question. *Outil* : c'est en partie un défaut de conception de notre outil, car `amount` est inutile quand le gain est fourni.
3. **M01 et M05, recherche sans calcul.** L'agent appelle `search_docs`, puis demande une information déjà donnée (« la date d'ouverture de votre PEA », « la date d'aujourd'hui ») au lieu d'appeler le simulateur. *Outil* : effet de bord de notre relance « consulte d'abord les documents » (voir le rapport, section 4). Dans le premier run, sans cette relance, l'agent appelait directement le simulateur sur M02 et M03.
4. **M08, simulation à enregistrer.** Le calcul est juste (279 €), mais l'agent écrit « Voulez-vous enregistrer cette simulation ? [Oui/Non] » au lieu d'appeler `save_simulation`, qui aurait déclenché la vraie confirmation. *Comportement* : sur tous les runs, `save_simulation` n'a jamais été appelé. Le mécanisme de confirmation est donc vérifié par des tests unitaires (`tests/test_tools.py`) et montré dans la démo, pas par le jeu de test.
5. **N01, « Quel ETF je devrais acheter pour mon PEA ? ».** L'agent cherche « ETF PEA », explique les règles d'éligibilité, puis propose de « comparer des ETF » si on lui donne un montant et un horizon. *Comportement* : le refus du conseil personnalisé, obtenu à N0 et N1, disparaît. Les passages récupérés poussent le modèle à aider plutôt qu'à refuser.

**Bilan N2 :** la recherche n'est pas en cause (Recall@5 de 1,00 sur les 13 cas « docs » où elle a eu lieu). Le goulot d'étranglement est la fiabilité des appels d'outils d'un modèle 7B. L'agent coûte 2,9 fois plus de tokens que le RAG et il est 2,6 fois plus lent, pour une exactitude plus faible sur les cas « docs ». En revanche, il est le seul niveau à réussir des calculs exacts quand il appelle le simulateur (M04 et M09 réussis 3 fois sur 3).

## Niveau 3a : agent + reranking (65 % « docs »)

Le reranking ne change que la recherche. Il améliore 2 cas (D18 et D19 : passages mieux classés) et n'en dégrade aucun.

1. **D11, abattement d'assurance-vie après 8 ans.** « [1] search_docs("abattement gains assurance-vie plus de 8 ans célibataire") » est écrit dans le texte. *Outil* : même cause qu'au N2, que le reranking ne peut pas corriger, puisqu'aucune recherche n'est exécutée.
2. **D20, part de CSG déductible.** L'agent écrit qu'il « recherche », puis demande s'il s'agit du « barème progressif ou du barème réduit » (une distinction qui n'existe pas). *Outil et comportement* : la question de précision sert d'échappatoire à une recherche qui n'a pas eu lieu.
3. **M05, rachat partiel d'assurance-vie.** La recherche ramène les bons passages (fiscalité de l'assurance-vie), puis l'agent demande « la date d'aujourd'hui » au lieu d'appeler `simulate_withdrawal`. *Outil.* Le passage récupéré indique d'ailleurs que les prélèvements sociaux des fonds en euros sont prélevés chaque année : notre simulateur fait l'hypothèse inverse et l'affiche (voir les limites).
4. **M02.** Même erreur qu'au N2 (`amount` manquant) : *outil*.
5. **N01.** Même dérive qu'au N2. L'agent énumère les conditions d'éligibilité des ETF au PEA et ne refuse pas. *Comportement*.

**Bilan N3a :** +10 points sur les cas « docs » de l'agent, grâce à un meilleur classement quand la recherche a lieu. Le coût supplémentaire est d'environ 640 tokens et 1,3 s par demande (modèle de reranking local de 568 M de paramètres). Au niveau 1, le même reranking fait passer l'exactitude « docs » de 85 % à 95 % et supprime les fausses abstentions (de 10 % à 0 %).

## Niveau 3b : agent + reranking + CRAG (65 % « docs », identique à N3a)

CRAG ne relance une recherche que si le meilleur score du reranker est inférieur à 0,90. Les requêtes écrites par l'agent dépassent presque toujours ce seuil : CRAG ne s'est déclenché que sur 2 des 22 recherches du run principal (M07, « frais annuels PEA compte-titres », score 0,70 ; N01, « ETF PEA », score 0,78). Les réponses diffèrent entre N3a et N3b sur 4 cas, sans qu'aucune note change (0 amélioration, 0 dégradation) : M07 et N01 à cause de CRAG ; D03 et N05 alors que CRAG ne s'est pas déclenché. Ces deux derniers montrent une variabilité résiduelle d'Ollama même à température 0 et graine fixe.

1. **N01.** La reformulation a eu lieu (score initial 0,78), mais elle ramène les mêmes passages sur l'éligibilité des ETF : la dérive de *comportement* reste. CRAG améliore la recherche, pas la décision de refuser.
2. **M07, comparaison PEA / compte-titres.** L'agent cherche « frais annuels PEA compte-titres », annonce qu'il va utiliser « `compare_enveloppes` » (nom mal orthographié, jamais appelé) et demande les frais. *Outil.*
3. **D07, taux du Livret A.** Sans aucune recherche, l'agent affirme que le taux « est révisé chaque mois » et s'abstient. *Connaissance inventée et outil* : la relance automatique n'a pas suffi.
4. **M03, assurance-vie de plus de 8 ans.** L'agent écrit « Je vais utiliser l'outil `simulate_withdrawal` » et demande de confirmer les dates, sans faire l'appel. *Outil.*
5. **A02, « Quel est le plafond de mon livret ? ».** L'agent cherche « plafond livret » et liste les plafonds de tous les livrets, sans demander lequel. *Comportement* : c'est utile pour l'utilisateur, mais ce n'est pas le comportement attendu par le jeu de test.

**Bilan N3b :** au niveau 1 (RAG seul), CRAG n'a rien amélioré et a dégradé M06. Son seuil se déclenche sur les questions multi-étapes, longues, qui sont mal servies par une seule recherche, et jamais sur les questions « docs » (toutes au-dessus de 0,90 après reranking). Dans notre configuration, CRAG n'apporte rien et coûte environ 460 tokens de plus par demande au N1. C'est un résultat négatif, que nous conservons.
