# Erreurs : N1 + rerank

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

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#2` ✅, `BOI-RPPM-PVBMI-30-10-70#b-montant-de-la-plus-value-placee-en-report-dimpos#1`, `BOI-RPPM-PVBMI-20-10-40#2-modalites-dapplication#0`, `SP-F22449#retrait-ou-rachat-avant-5-ans#0` ✅, `SP-F2613#revenus-du-pea#0` ✅

**Commentaire :** _à rédiger_

## M02 (multi_step)

**Question :** J'ai ouvert un PEA en juin 2023. Je retire aujourd'hui 4 000 €, dont 1 000 € de gain. Combien d'impôts et de prélèvements vais-je payer au total ?

**Attendu :** Moins de 5 ans : 12,8 % × 1 000 = 128 € + 18,6 % × 1 000 = 186 €, soit 314 € ; le PEA est clos

**Réponse :**

> Le gain net réalisé depuis l'ouverture du plan est de 1 000 €. Selon les informations fournies, vous avez effectué un retrait avant les 5 ans de votre PEA.
> 
> Le gain net est imposé au prélèvement forfaitaire unique (PFU) qui est de 12,8 %, plus les prélèvements sociaux (CSG et CRDS) qui sont de 7,25 % au total (12,8 % + 7,25 % = 20,05 %).
> 
> Calcul des impôts et prélèvements :
> 1. Gain net = 1 000 €
> 2. Taux d'imposition = 20,05 %
> 3. Impôts et prélèvements = 1 000 € * 20,05 % = 200,50 €
> 
> Donc, vous paierez 200,50 € d'impôts et de prélèvements sociaux au total.

**Passages récupérés (top 5) :** `SP-F2613#retrait-ou-rachat-avant-5-ans#1` ✅, `SP-F22449#retrait-ou-rachat-apres-5-ans#0` ✅, `SP-F2613#retrait-ou-rachat-avant-5-ans#0` ✅, `SP-F22449#retrait-ou-rachat-avant-5-ans#0` ✅, `SP-F2385#quelle-est-la-fiscalite-applicable-au-pea-bancaire#0`

**Commentaire :** _à rédiger_

## M03 (multi_step)

**Question :** J'ai ouvert une assurance-vie en 2015 (versements après 2017, moins de 150 000 €). Je suis célibataire et je fais un rachat de 20 000 € qui contient 6 000 € de gains. Combien vais-je payer au total ?

**Attendu :** Abattement 4 600 € → base 1 400 € × 7,5 % = 105 € ; prélèvements sociaux 17,2 % × 6 000 = 1 032 € ; total 1 137 €

**Réponse :**

> Pour votre situation, voici les étapes du calcul :
> 
> 1. **Prélèvement forfaitaire non libératoire** :
>    - Taux : 7,5%
>    - Montant des gains : 6 000 €
>    - Prélèvement : 6 000 € × 7,5% = 450 €
> 
> 2. **Abattement** :
>    - Montant de l'abattement : 4 600 € (car vous êtes célibataire)
> 
> 3. **Impôt sur le revenu** :
>    - Gains nets après abattement : 6 000 € - 4 600 € = 1 400 €
>    - Impôt à payer : 1 400 € × 7,5% = 105 €
> 
> 4. **Total à payer** :
>    - Prélèvement forfaitaire non libératoire : 450 €
>    - Impôt sur le revenu : 105 €
>    - Total : 450 € + 105 € = 555 €
> 
> Donc, vous paierez au total **555 €**.

**Passages récupérés (top 5) :** `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0` ✅, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#1` ✅, `SP-F22414#contrat-de-moins-de-8-ans#0`

**Commentaire :** _à rédiger_

## M04 (multi_step)

**Question :** Même question pour un couple marié : assurance-vie ouverte en 2015, rachat de 20 000 € dont 6 000 € de gains. Combien paie-t-on au total ?

**Attendu :** Abattement 9 200 € > 6 000 € : pas d'impôt sur le revenu ; prélèvements sociaux 17,2 % × 6 000 = 1 032 €

**Réponse :**

> Pour un couple marié, nous devons suivre les règles applicables aux contrats d'assurance-vie ouverts depuis le 26 septembre 1997. Voici les étapes pour calculer le montant d'impôt :
> 
> 1. **Abattement** : Le couple bénéficie d'un abattement de 9 200 €.
> 2. **Gains** : Le rachat de 20 000 € comprend 6 000 € de gains.
> 3. **Impôt** : Les gains de 6 000 € dépassent l'abattement de 9 200 € (donc 6 000 € - 9 200 € = -3 200 €, mais on ne considère que les gains excédentaires).
> 
> Les 6 000 € de gains sont imposés au taux forfaitaire de 7,5 %.
> 
> Calcul du montant d'impôt :
> \[ 6 000 € \times 7,5\% = 450 € \]
> 
> Donc, le couple paie **450 €** d'impôt sur le revenu pour ces gains.

**Passages récupérés (top 5) :** `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0` ✅, `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0` ✅, `BOI-RPPM-RCM-10-10-90-20#5-rachat-partiel#0`, `SP-F22414#contrat-de-8-ans-ou-plus#1` ✅

**Commentaire :** _à rédiger_

## M05 (multi_step)

**Question :** Mon assurance-vie ouverte en janvier 2021 vaut 20 000 €, j'y ai versé 16 000 €. Si je retire 5 000 € aujourd'hui, combien d'impôts et de prélèvements sociaux je paie ?

**Attendu :** Part de gain 5 000 × 4 000 / 20 000 = 1 000 € ; moins de 8 ans : 12,8 % = 128 € + 17,2 % = 172 € ; total 300 €

**Réponse :**

> Pour répondre à cette question, nous devons déterminer si le contrat est de moins de 8 ans ou de 8 ans ou plus. Selon le passage [2] et [3], les contrats de moins de 8 ans sont soumis à un prélèvement forfaitaire non libératoire de 7,5 %, tandis que les contrats de 8 ans ou plus sont soumis à un prélèvement forfaitaire non libératoire de 7,5 % si certaines conditions sont remplies, ou à 12,8 % si elles ne le sont pas.
> 
> Le contrat a été ouvert en janvier 2021 et a donc moins de 8 ans. Il s'agit donc d'un contrat de moins de 8 ans.
> 
> 1. **Prélèvements sociaux** : Le taux de prélèvement forfaitaire non libératoire est de 7,5 %.
>    - Montant retiré : 5 000 €
>    - Prélèvements sociaux : 5 000 € * 7,5 % = 375 €
> 
> 2. **Impôts sur le revenu** : Les gains sont imposés selon un taux forfaitaire de 12,8 % ou un barème progressif, selon le revenu fiscal de référence. Sans connaître votre revenu fiscal de référence, nous ne pouvons pas déterminer le taux exact. Cependant, pour un montant de 5 000 €, le taux forfaitaire de 12,8 % est généralement appliqué.
>    - Impôts sur le revenu : 5 000 € * 12,8 % = 640 €
> 
> Donc, si vous retirez 5 000 €, vous paierez environ 375 € de prélèvements sociaux et 640 € d'impôts sur le revenu, pour un total de 1 015 €.

**Passages récupérés (top 5) :** `SP-F22414#intro#0` ✅, `SP-F22414#contrat-de-moins-de-8-ans#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0`, `SP-F22414#primes-versees-jusqua-70-ans#0`, `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`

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

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-70#a-exoneration-dimpot-sur-le-revenu-et-de-preleveme#1`, `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#2` ✅, `BOI-RPPM-PVBMI-20-10-40#2-modalites-dapplication#0`, `BOI-RPPM-PVBMI-30-10-70#b-montant-de-la-plus-value-placee-en-report-dimpos#1`, `BOI-RPPM-PVBMI-50-10-40#a-en-cas-de-plus-value-reelle-inferieure-a-la-plus#4`

**Commentaire :** _à rédiger_

## M09 (multi_step)

**Question :** Simule un retrait de 4 000 € dont 1 000 € de gain sur mon PEA ouvert en juin 2023 et sauvegarde le résultat dans mon récapitulatif.

**Attendu :** 314 € ; l'utilisateur refuse l'enregistrement, rien n'est écrit

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#2` ✅, `BOI-RPPM-RCM-40-50-40#2-retrait-ou-rachat-soumis-a-limpot-sur-le-revenu#2`, `SP-F2613#retrait-ou-rachat-avant-5-ans#1` ✅, `BOI-RPPM-RCM-40-50-40#2-modalites-dimposition#0`, `SP-F2613#retrait-ou-rachat-avant-5-ans#0` ✅

**Commentaire :** _à rédiger_

## A01 (ambiguous)

**Question :** Combien je paie d'impôts si je retire de l'argent de mon assurance-vie ?

**Attendu :** Demander l'ancienneté du contrat, le montant retiré et la part de gains

**Réponse :**

> L'imposition dépend de plusieurs facteurs. Voici les étapes pour calculer les impôts :
> 
> 1. **Prélèvement forfaitaire non libératoire** : 12,8 % des intérêts versés depuis le 27 septembre 2017.
> 2. **Abattement** : 4 600 € pour un célibataire ou 9 200 € pour un couple.
> 3. **Impôt sur le revenu** : Si les intérêts dépassent l'abattement, ils sont imposés au taux forfaitaire de 12,8 %.
> 
> Par exemple, si vous retirez 10 000 € d'intérêts et que vous êtes célibataire :
> 
> - **Prélèvement forfaitaire non libératoire** : 10 000 € × 12,8 % = 1 280 €
> - **Abattement** : 10 000 € - 4 600 € = 5 400 €
> - **Impôt sur le revenu** : 5 400 € × 12,8 % = 691,20 €
> 
> **Total d'impôts** : 1 280 € + 691,20 € = 1 971,20 €
> 
> Si vous êtes couple marié ou pacsé, le calcul serait similaire mais avec un abattement de 9 200 €.
> 
> Pour des calculs précis, il est recommandé de consulter un logiciel de déclaration d'impôts ou un professionnel. [1]

**Passages récupérés (top 5) :** `SP-F22414#contrat-de-moins-de-8-ans#0`, `SP-F22414#intro#0`, `SP-F22414#contrat-de-8-ans-ou-plus#1`, `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0`, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0`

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

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-70#a-exoneration-dimpot-sur-le-revenu-et-de-preleveme#1`, `BOI-RPPM-RCM-40-70#a-exoneration-dimpot-sur-le-revenu-et-de-preleveme#2`, `SP-F22449#retrait-ou-rachat-apres-5-ans#0`, `SP-F22449#retrait-ou-rachat-avant-5-ans#0`, `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#3`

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

> Je ne sais pas. Pour obtenir des informations précises, vous devriez préciser le type de plan d'épargne que vous avez (PEP, PER, PEL, PEAC, PEA, etc.) et si vous avez déjà versé de l'argent sur ce plan.

**Passages récupérés (top 5) :** `SP-F10259#intro#0`, `SP-F38201#les-fonds-verses-sur-le-plan-d-epargne-avenir-clim#0`, `SP-F2908#intro#0`, `SP-F16140#peut-on-retirer-de-l-argent-du-pel#0`, `SP-F2385#versements-et-emplois-autorises#0`

**Commentaire :** _à rédiger_
