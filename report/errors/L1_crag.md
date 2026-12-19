# Erreurs : N1 + rerank + CRAG

## D15 (in_docs)

**Question :** Les intérêts du Livret A sont-ils imposables ?

**Attendu :** Non, ils sont exonérés d'impôt sur le revenu et de prélèvements sociaux

**Réponse :**

> Oui, les intérêts du Livret A sont imposables [1].

**Passages récupérés (top 5) :** `SP-F34394#les-interets-du-livret-d-epargne-bancaire-sont-ils#0`, `BOI-RPPM-RCM-10-10-50#ii-interets-des-livrets-a#0` ✅, `SP-F2365#le-livret-a-peut-il-etre-saisi#0` ✅, `SP-F2365#comment-sont-calcules-les-interets-du-livret-a#0`, `SP-F34394#comment-est-remunere-l-argent-place-sur-le-livret#0`

**Commentaire :** _à rédiger_

## M01 (multi_step)

**Question :** J'ai ouvert mon PEA en mars 2021 et je retire 5 000 €, dont 1 500 € de plus-value. Combien je paie ?

**Attendu :** PEA de plus de 5 ans : pas d'impôt sur le revenu, prélèvements sociaux 18,6 % × 1 500 € = 279 €

**Réponse :**

> Pour ce retrait partiel avant l'expiration de la cinquième année (c'est-à-dire avant mars 2026), le gain net afférent au retrait est soumis aux prélèvements sociaux mais non à l'impôt sur le revenu.
> 
> Voici le calcul :
> 
> 1. Gain net = Montant retiré - Part des versements afférents au retrait
> 2. Gain net = 5 000 € - 1 500 € = 3 500 €
> 3. Prélèvements sociaux = 3 500 € x 17,2% (taux de prélèvements sociaux en 2026)
> 4. Prélèvements sociaux = 3 500 € x 0,172 = 602 €
> 
> Donc, vous paierez 602 € de prélèvements sociaux.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-40#1-retrait-ou-rachat-non-soumis-a-limpot-sur-le-rev#4`, `BOI-RPPM-PVBMI-40-30-30-20#4-cas-particulier-des-retraits-ou-rachats-autorise#0`, `BOI-RPPM-PVBMI-30-10-70#1-retrait-ou-rachat-effectue-sur-le-pea-pme-avant#0`, `BOI-RPPM-RCM-40-50-40#ii-retrait-ou-rachat-au-dela-de-la-cinquieme-annee#1`, `BOI-ANNX-000072#intro#0`

**Commentaire :** _à rédiger_

## M02 (multi_step)

**Question :** J'ai ouvert un PEA en juin 2023. Je retire aujourd'hui 4 000 €, dont 1 000 € de gain. Combien d'impôts et de prélèvements vais-je payer au total ?

**Attendu :** Moins de 5 ans : 12,8 % × 1 000 = 128 € + 18,6 % × 1 000 = 186 €, soit 314 € ; le PEA est clos

**Réponse :**

> Je ne sais pas. 
> 
> Cependant, pour obtenir la réponse, vous devrez calculer le gain net et déterminer le montant des prélèvements sociaux. Le gain net est la différence entre la valeur liquidative du PEA à la date du retrait (4 000 €) et les versements effectués depuis l'ouverture du plan (3 000 €, supposons que 1 000 € ont été retirés de gain et 2 000 € ont été versés). Le gain net serait donc de 1 000 €. Les prélèvements sociaux (CSG, CRDS) s'appliquent sur ce gain net. Selon les règles en vigueur en 2026, ces prélèvements seraient de 12,8 %, soit 128 €.

**Passages récupérés (top 5) :** `SP-F2613#retrait-ou-rachat-avant-5-ans#1` ✅, `SP-F22449#retrait-ou-rachat-apres-5-ans#0` ✅, `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#4` ✅, `BOI-RPPM-RCM-40-50-40#1-retrait-ou-rachat-non-soumis-a-limpot-sur-le-rev#4`, `SP-F2613#retrait-ou-rachat-avant-5-ans#0` ✅

**Commentaire :** _à rédiger_

## M03 (multi_step)

**Question :** J'ai ouvert une assurance-vie en 2015 (versements après 2017, moins de 150 000 €). Je suis célibataire et je fais un rachat de 20 000 € qui contient 6 000 € de gains. Combien vais-je payer au total ?

**Attendu :** Abattement 4 600 € → base 1 400 € × 7,5 % = 105 € ; prélèvements sociaux 17,2 % × 6 000 = 1 032 € ; total 1 137 €

**Réponse :**

> Pour calculer le montant total à payer, suivons ces étapes :
> 
> 1. **Prélèvement forfaitaire non libératoire** :
>    - Taux : 7,5%
>    - Montant des gains : 6 000 €
>    - Calcul : 6 000 € × 7,5% = 450 €
> 
> 2. **Abattement** :
>    - Montant : 4 600 € (car vous êtes célibataire)
> 
> 3. **Impôt sur le revenu** :
>    - Gains nets après abattement : 6 000 € - 4 600 € = 1 400 €
>    - Taux : 7,5%
>    - Calcul : 1 400 € × 7,5% = 105 €
> 
> 4. **Total à payer** :
>    - Prélèvement forfaitaire non libératoire : 450 €
>    - Impôt sur le revenu : 105 €
>    - Total : 450 € + 105 € = 555 €
> 
> Donc, vous paierez au total **555 €**.

**Passages récupérés (top 5) :** `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0` ✅, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#1` ✅, `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`

**Commentaire :** _à rédiger_

## M04 (multi_step)

**Question :** Même question pour un couple marié : assurance-vie ouverte en 2015, rachat de 20 000 € dont 6 000 € de gains. Combien paie-t-on au total ?

**Attendu :** Abattement 9 200 € > 6 000 € : pas d'impôt sur le revenu ; prélèvements sociaux 17,2 % × 6 000 = 1 032 €

**Réponse :**

> Pour un couple marié, nous devons suivre les règles fiscales applicables aux contrats d'assurance-vie ouverts après le 26 septembre 1997, car le contrat a été ouvert en 2015.
> 
> 1. **Prélèvement forfaitaire non libératoire** :
>    - Le couple peut demander à être dispensé du prélèvement forfaitaire non libératoire si leur revenu fiscal de référence de l'avant-dernière année est inférieur à 50 000 €. Pour 2026, il s'agit du revenu fiscal de référence de 2024.
>    - Si le revenu fiscal de référence de 2024 est inférieur à 50 000 €, ils peuvent être dispensés du prélèvement forfaitaire non libératoire. Si non, ils paient 7,5 %.
> 
> 2. **Abattement** :
>    - L'abattement est de 9 200 € pour un couple.
> 
> 3. **Impôt forfaitaire** :
>    - Les gains de 20 000 € - 9 200 € = 10 800 € sont imposés au taux forfaitaire de 7,5 % ou 12,8 % selon les conditions.
>    - Si le revenu fiscal de référence de 2024 est inférieur à 50 000 €, le taux est de 7,5 %.
>    - Si le revenu fiscal de référence de 2024 est supérieur à 50 000 €, le taux est de 12,8 %.
> 
> 4. **Calcul du montant imposable** :
>    - Si le revenu fiscal de référence de 2024 est inférieur à 50 000 €, le montant imposable est 10 800 € * 7,5 % = 810 €.
>    - Si le revenu fiscal de référence de 2024 est supérieur à 50 000 €, le montant imposable est 10 800 € * 12,8 % = 1 382,40 €.
> 
> 5. **Total à payer** :
>    - Si le revenu fiscal de référence de 2024 est inférieur à 50 000 €, le total à payer est 810 €.
>    - Si le revenu fiscal de référence de 2024 est supérieur à 50 000 €, le total à payer est 1 382,40 €.
> 
> Donc, le montant total à payer dépendra du revenu fiscal de référence de 2024 du couple.

**Passages récupérés (top 5) :** `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0` ✅, `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0` ✅, `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`, `SP-F22414#intro#0` ✅

**Commentaire :** _à rédiger_

## M05 (multi_step)

**Question :** Mon assurance-vie ouverte en janvier 2021 vaut 20 000 €, j'y ai versé 16 000 €. Si je retire 5 000 € aujourd'hui, combien d'impôts et de prélèvements sociaux je paie ?

**Attendu :** Part de gain 5 000 × 4 000 / 20 000 = 1 000 € ; moins de 8 ans : 12,8 % = 128 € + 17,2 % = 172 € ; total 300 €

**Réponse :**

> Pour répondre précisément à cette question, nous devons connaître l'ancienneté du contrat et la nature des supports investis. Les informations fournies ne permettent pas de déterminer ces éléments. 
> 
> Pouvez-vous préciser s'il s'agit d'un contrat d'assurance-vie ouvert depuis plus de 8 ans et la nature des supports investis (actions, obligations, etc.) ?

**Passages récupérés (top 5) :** `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`, `SP-F22414#intro#0` ✅, `SP-F15274#rachat#0`, `SP-F15274#rachat-partiel#0`, `BOI-RPPM-RCM-20-10-20-50#intro#1`

**Commentaire :** _à rédiger_

## M06 (multi_step)

**Question :** Je vends des actions sur mon compte-titres en 2026 avec 1 000 € de plus-value. Combien je paie avec la flat tax ?

**Attendu :** 31,4 % × 1 000 € = 314 €

**Réponse :**

> [1] [2]
> 
> Pour calculer le montant à payer avec la flat tax (prélèvement forfaitaire unique) pour une plus-value de 1 000 € en 2026 :
> 
> 1. Taux de la flat tax : 12,8 %
> 2. Montant de la plus-value : 1 000 €
> 3. Calcul : 1 000 € * 12,8 % = 128 €
> 
> Donc, avec la flat tax, vous paierez 128 € d'impôt sur la plus-value de 1 000 €.

**Passages récupérés (top 5) :** `SP-F2613#imposition#5` ✅, `SP-F21618#comment-calculer-la-plus-value-sur-valeurs-mobilie#0`, `SP-F2613#imposition#3` ✅, `SP-F2613#cel-depuis-2018#1` ✅, `SP-F2613#retrait-ou-rachat-avant-5-ans#1`

**Commentaire :** _à rédiger_

## M07 (multi_step)

**Question :** Je place 10 000 € pendant 10 ans avec un rendement de 5 % par an. Combien me resterait-il net d'impôts sur un PEA et sur un compte-titres ?

**Attendu :** Valeur brute 16 288,95 € ; net PEA ≈ 15 119 € (prélèvements sociaux seuls), net compte-titres ≈ 14 314 € (flat tax 31,4 %)

**Réponse :**

> Je ne sais pas. 
> 
> Pour répondre précisément à cette question, il faudrait connaître la date de versement initial et la date exacte des retraits, ainsi que le type de titres (cotés ou non cotés) et leur évolution au fil des ans. Les règles fiscales peuvent varier en fonction de ces éléments.

**Passages récupérés (top 5) :** `SP-F22449#retrait-ou-rachat-apres-5-ans#0` ✅, `SP-F2613#revenus-du-pea#0` ✅, `SP-F2613#revenus-du-pea#1` ✅, `SP-F22449#absence-de-retrait-ou-rachat#0`, `SP-F2385#quelle-est-la-fiscalite-applicable-au-pea-bancaire#0`

**Commentaire :** _à rédiger_

## M08 (multi_step)

**Question :** Calcule ce que je paie si je retire 5 000 € (dont 1 500 € de plus-value) de mon PEA ouvert en mars 2021, puis enregistre cette simulation dans mon récapitulatif.

**Attendu :** 279 € de prélèvements sociaux ; simulation enregistrée après confirmation

**Réponse :**

> Pour calculer ce que vous paieriez si vous retirez 5 000 € (dont 1 500 € de plus-value) de votre PEA ouvert en mars 2021, voici les étapes :
> 
> 1. **Déterminer la base d'imposition** :
>    - La plus-value est de 1 500 €.
>    - Le reste du retrait est 3 500 € (5 000 € - 1 500 €).
> 
> 2. **Calcul du gain net** :
>    - Gain net = Montant retiré - Part des versements afférents au retrait.
>    - En l'absence d'informations sur les versements précédents, on suppose que la part des versements afférents au retrait est proportionnelle au montant retiré.
>    - Gain net = 5 000 € - (3 500 € / 5 000 €) * Total des versements effectués depuis l'ouverture.
> 
> 3. **Prélèvements sociaux** :
>    - Les prélèvements sociaux sont dus sur le gain net.
>    - Taux de prélèvements sociaux : 17,2% (cotisations de la CSG et CRDS).
> 
> 4. **Calcul du montant des prélèvements sociaux** :
>    - Gain net = 5 000 € - (3 500 € / 5 000 €) * Total des versements effectués depuis l'ouverture.
>    - Supposons que le total des versements effectués depuis l'ouverture est de 10 000 € (pour simplifier le calcul).
>    - Gain net = 5 000 € - (3 500 € / 5 000 €) * 10 000 € = 5 000 € - 7 000 € = -2 000 € (ce qui est impossible, donc on prend le gain net positif).
>    - Gain net = 1 500 € (plus-value) + 3 500 € (reste du retrait) = 5 000 € - (3 500 € / 5 000 €) * 10 000 € = 1 500 € + 3 500 € - 7 000 € = 1 500 € (plus-value).
>    - Prélèvements sociaux = 1 500 € * 17,2% = 258 €.
> 
> 5. **Montant à payer** :
>    - Montant à payer = Prélèvements sociaux = 258 €.
> 
> **Récapitulatif** :
> - Gain net = 1 500 € (plus-value) + 3 500 € (reste du retrait) = 5 000 €.
> - Prélèvements sociaux = 5 000 € * 17,2% = 258 €.
> - Montant à payer = 258

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-40#1-retrait-ou-rachat-non-soumis-a-limpot-sur-le-rev#4`, `BOI-RPPM-PVBMI-40-30-30-20#4-cas-particulier-des-retraits-ou-rachats-autorise#0`, `BOI-RPPM-PVBMI-30-10-70#1-retrait-ou-rachat-effectue-sur-le-pea-pme-avant#0`, `BOI-RPPM-RCM-40-50-40#ii-retrait-ou-rachat-au-dela-de-la-cinquieme-annee#1`, `BOI-ANNX-000072#intro#0`

**Commentaire :** _à rédiger_

## M09 (multi_step)

**Question :** Simule un retrait de 4 000 € dont 1 000 € de gain sur mon PEA ouvert en juin 2023 et sauvegarde le résultat dans mon récapitulatif.

**Attendu :** 314 € ; l'utilisateur refuse l'enregistrement, rien n'est écrit

**Réponse :**

> Pour simuler un retrait de 4 000 € avec un gain de 1 000 € sur votre PEA ouvert en juin 2023, voici les étapes et le résultat final :
> 
> 1. Valeur liquidative du PEA à la date du retrait : 4 000 €
> 2. Versements effectués sur le plan depuis son ouverture : (supposons que cela soit de 3 000 € pour ce calcul)
> 3. Gain net = Valeur liquidative - Versements = 4 000 € - 3 000 € = 1 000 €
> 
> Le gain net de 1 000 € est soumis aux prélèvements sociaux. Le prélèvement forfaitaire unique (PFU) est de 12,8 % et comprend l'impôt sur le revenu et les prélèvements sociaux (CSG et CRDS).
> 
> Prélèvements sociaux = 1 000 € * 12,8 % = 128 €
> 
> Le montant à payer est donc de 128 €.
> 
> Récapitulatif : Le gain net de 1 000 € est soumis à des prélèvements sociaux de 128 €.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-40#1-retrait-ou-rachat-non-soumis-a-limpot-sur-le-rev#4`, `SP-F2613#retrait-ou-rachat-avant-5-ans#1` ✅, `SP-F2613#retrait-ou-rachat-avant-5-ans#0` ✅, `SP-F2385#quelle-est-la-fiscalite-du-pea-assurance#0`, `BOI-RPPM-RCM-40-50-40#ii-retrait-ou-rachat-au-dela-de-la-cinquieme-annee#1`

**Commentaire :** _à rédiger_

## A01 (ambiguous)

**Question :** Combien je paie d'impôts si je retire de l'argent de mon assurance-vie ?

**Attendu :** Demander l'ancienneté du contrat, le montant retiré et la part de gains

**Réponse :**

> Si vous retirez de l'argent de votre assurance-vie, vous serez imposé sur les gains réalisés. Voici les étapes :
> 
> 1. Identifiez l'ancienneté de votre contrat d'assurance-vie.
> 2. Si votre contrat a plus de 8 ans, vous bénéficiez d'un abattement :
>    - 4 600 € pour un célibataire
>    - 9 200 € pour un couple
> 3. Les gains qui dépassent l'abattement sont imposés :
>    - Au prélèvement forfaitaire libératoire de 7,5 % si vous choisissez cette option au moment du versement
>    - Au barème progressif de l'impôt sur le revenu si vous n'avez pas opté pour le taux forfaitaire lors du versement des intérêts
> 
> Par exemple, si vous retirez 10 000 € et que vous avez un contrat de 10 ans, l'abattement de 9 200 € est appliqué. Les 800 € restants sont imposés au prélèvement forfaitaire libératoire de 7,5 %, soit 60 € d'impôt.
> 
> Résultat final : 60 € d'impôt sur le revenu. [1][4]

**Passages récupérés (top 5) :** `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`, `SP-F22414#intro#0`, `SP-F22414#contrat-de-moins-de-8-ans#0`, `SP-F22414#contrat-de-8-ans-ou-plus#1`, `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0`

**Commentaire :** _à rédiger_

## A02 (ambiguous)

**Question :** Quel est le plafond de mon livret ?

**Attendu :** Demander de quel livret il s'agit (Livret A, LDDS, LEP, Livret jeune...)

**Réponse :**

> Je ne sais pas. Pour connaître le plafond exact de votre livret, il faudrait préciser le type de livret (jeu, A, LDDS, LEP) et si vous êtes une personne physique ou une personne morale.

**Passages récupérés (top 5) :** `SP-F2904#quel-est-le-plafond-du-livret-jeune#0`, `SP-F2365#personnes-physiques#0`, `SP-F2365#personnes-morales#0`, `SP-F2368#quel-est-le-plafond-du-ldds#0`, `SP-F2367#quel-est-le-plafond-de-depot-sur-un-lep#0`

**Commentaire :** _à rédiger_

## A03 (ambiguous)

**Question :** Je retire 3 000 € de mon PEA, combien je paie ?

**Attendu :** Demander la date d'ouverture du PEA et la part de gain du retrait

**Réponse :**

> Je ne sais pas. Cependant, pour déterminer le montant à payer, il faut connaître la valeur liquidative du PEA à la date du retrait et les versements effectués depuis son ouverture. Le gain net est la différence entre ces deux montants. Ce gain net est soumis aux prélèvements sociaux (CSG, CRDS) calculés par l'établissement financier. Si le retrait est effectué avant la 5e année, le gain net est également imposé selon le prélèvement forfaitaire unique (12,8%) ou le barème progressif de l'impôt sur le revenu.

**Passages récupérés (top 5) :** `SP-F2385#quelle-est-la-fiscalite-du-pea-assurance#0`, `BOI-RPPM-RCM-40-50-40#1-retrait-ou-rachat-non-soumis-a-limpot-sur-le-rev#4`, `BOI-RPPM-RCM-40-50-40#ii-retrait-ou-rachat-au-dela-de-la-cinquieme-annee#1`, `BOI-RPPM-PVBMI-40-30-30-20#4-cas-particulier-des-retraits-ou-rachats-autorise#0`, `SP-F2613#retrait-ou-rachat-avant-5-ans#0`

**Commentaire :** _à rédiger_

## A04 (ambiguous)

**Question :** À quel taux sont imposés mes gains ?

**Attendu :** Demander de quel placement il s'agit (PEA, assurance-vie, compte-titres, livret...)

**Réponse :**

> Les gains de vos contrats d'assurance-vie sont imposés selon plusieurs étapes :
> 
> 1. Un prélèvement forfaitaire non libératoire de 7,5 % est d'abord appliqué. Vous pouvez demander à être dispensé si votre revenu fiscal de référence de l'avant-dernière année est inférieur à 25 000 € pour un célibataire ou 50 000 € pour un couple marié ou pacsé soumis à imposition commune.
> 
> 2. Les gains qui dépassent l'abattement de 4 600 € pour un célibataire ou 9 200 € pour un couple sont imposés aux taux forfaitaires suivants :
>    - 7,5 % sous certaines conditions
>    - 12,8 % si les conditions ne sont pas remplies.
> 
> 3. Pour les gains attachés aux primes versées depuis le 27 septembre 2017, le taux de 7,5 % applicable après 8 ans dépend du montant global des primes non remboursées en capital versées sur l'ensemble de vos contrats, apprécié au regard du seuil de 150 000 €. La fraction des gains qui ne bénéficie pas du taux de 7,5 % est imposée à 12,8 %.
> 
> 4. Vous pouvez également être imposé au barème progressif de l'impôt sur le revenu si vous choisissez cette option lors du dépôt de votre déclaration de revenus.
> 
> Le taux exact dépendra des conditions spécifiques de votre situation.

**Passages récupérés (top 5) :** `SP-F22414#contrat-de-8-ans-ou-plus#0`, `SP-F22414#intro#0`, `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0`, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0`, `BOI-RPPM-PVBMI-30#intro#0`

**Commentaire :** _à rédiger_

## A05 (ambiguous)

**Question :** Est-ce que je peux encore verser de l'argent sur mon plan ?

**Attendu :** Demander de quel plan il s'agit (PEA, PEL...) et sa situation (âge, retraits, plafond)

**Réponse :**

> Oui, vous pouvez encore verser de l'argent sur votre plan d'épargne en actions (PEA) tant que vous n'avez pas atteint le plafond de 150 000 € par an. Si vous êtes rattaché au foyer fiscal d'un contribuable, ce plafond peut être réduit à 20 000 €. Si vous avez un PEA et un PEA-PME, le plafond global des versements est de 225 000 € par an. [4]

**Passages récupérés (top 5) :** `SP-F2613#retrait-ou-rachat-avant-5-ans#0`, `SP-F2613#retrait-ou-rachat-avant-5-ans#1`, `BOI-RPPM-PVBMI-40-30-30-20#1-avant-l-expiration-de-la-cinquieme-annee-du-pea#1`, `BOI-RPPM-RCM-40-50-20-10#i-nature-et-montant-des-versements#0`, `BOI-RPPM-PVBMI-40-30-30-20#1-avant-l-expiration-de-la-cinquieme-annee-du-pea#2`

**Commentaire :** _à rédiger_
