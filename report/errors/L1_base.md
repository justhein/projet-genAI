# Erreurs : N1 RAG hybride

## D15 (in_docs)

**Question :** Les intérêts du Livret A sont-ils imposables ?

**Attendu :** Non, ils sont exonérés d'impôt sur le revenu et de prélèvements sociaux

**Réponse :**

> Oui, les intérêts du Livret A sont imposables [1].

**Passages récupérés (top 5) :** `SP-F34394#les-interets-du-livret-d-epargne-bancaire-sont-ils#0`, `SP-F2365#comment-sont-calcules-les-interets-du-livret-a#0`, `BOI-RPPM-RCM-10-10-50#ii-interets-des-livrets-a#0` ✅, `SP-F2365#le-livret-a-peut-il-etre-saisi#0` ✅, `SP-F34394#comment-est-remunere-l-argent-place-sur-le-livret#0`

**Commentaire :** _à rédiger_

## D16 (in_docs)

**Question :** Quel est le taux global de la flat tax (prélèvement forfaitaire unique) en 2026 ?

**Attendu :** 31,4 % (12,8 % d'impôt + 18,6 % de prélèvements sociaux)

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `SP-F2372#quelle-est-la-fiscalite-du-compte-a-terme-cat#0` ✅, `SP-F2613#imposition#1`, `SP-F2613#imposition#5`, `SP-F2613#imposition#3`, `SP-F2613#cel-depuis-2018#1`

**Commentaire :** _à rédiger_

## D18 (in_docs)

**Question :** En dessous de quel revenu fiscal de référence une personne seule peut-elle demander à être dispensée du prélèvement forfaitaire non libératoire sur son assurance-vie ?

**Attendu :** 25 000 € (50 000 € pour un couple)

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `SP-F22414#contrat-de-moins-de-8-ans#0` ✅, `BOI-RPPM-RCM-30-10-20-20#2-caracteristiques-de-l-option#0`, `BOI-LETTRE-000214#intro#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0` ✅, `BOI-RPPM-RCM-30-10-20-20#2-caracteristiques-de-l-option#1`

**Commentaire :** _à rédiger_

## M01 (multi_step)

**Question :** J'ai ouvert mon PEA en mars 2021 et je retire 5 000 €, dont 1 500 € de plus-value. Combien je paie ?

**Attendu :** PEA de plus de 5 ans : pas d'impôt sur le revenu, prélèvements sociaux 18,6 % × 1 500 € = 279 €

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-PVBMI-30-10-70#b-montant-de-la-plus-value-placee-en-report-dimpos#1`, `BOI-RPPM-PVBMI-30-10-70#b-montant-de-la-plus-value-placee-en-report-dimpos#0`, `BOI-RPPM-PVBMI-20-10-40#2-modalites-dapplication#0`, `BOI-RPPM-RCM-40-50-20-10#1-regime-applicable-au-cedant#0`, `BOI-RPPM-PVBMI-30-10-70#b-versement-sur-un-pea-pme-du-prix-de-cession-ou-d#0`

**Commentaire :** _à rédiger_

## M02 (multi_step)

**Question :** J'ai ouvert un PEA en juin 2023. Je retire aujourd'hui 4 000 €, dont 1 000 € de gain. Combien d'impôts et de prélèvements vais-je payer au total ?

**Attendu :** Moins de 5 ans : 12,8 % × 1 000 = 128 € + 18,6 % × 1 000 = 186 €, soit 314 € ; le PEA est clos

**Réponse :**

> Je ne sais pas. 
> 
> Pour répondre précisément à cette question, il faudrait connaître la situation fiscale du titulaire du PEA (revenus, barème d'imposition, etc.) et les montants exacts des versements effectués depuis l'ouverture du PEA. Selon les informations fournies, le gain de 1 000 € sera imposable et soumis aux prélèvements sociaux, mais les montants exacts dépendent des revenus du titulaire.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-30#2-regularisations-ulterieures-en-cas-de-cloture-du#1`, `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#2` ✅, `BOI-RPPM-RCM-40-50-40#2-retrait-ou-rachat-soumis-a-limpot-sur-le-revenu#2`, `BOI-ANNX-000072#intro#0`, `BOI-ANNX-000072#intro#1`

**Commentaire :** _à rédiger_

## M03 (multi_step)

**Question :** J'ai ouvert une assurance-vie en 2015 (versements après 2017, moins de 150 000 €). Je suis célibataire et je fais un rachat de 20 000 € qui contient 6 000 € de gains. Combien vais-je payer au total ?

**Attendu :** Abattement 4 600 € → base 1 400 € × 7,5 % = 105 € ; prélèvements sociaux 17,2 % × 6 000 = 1 032 € ; total 1 137 €

**Réponse :**

> [4]
> 
> 1. Les 6 000 € de gains sont soumis à un prélèvement forfaitaire non libératoire de 7,5 % :
>    - 6 000 € x 7,5 % = 450 €
> 
> 2. Les gains sont déduits de l'abattement de 4 600 € :
>    - 4 600 € - 6 000 € = -1 400 € (le montant de gains excède l'abattement)
> 
> 3. Comme les gains dépassent l'abattement, ils sont imposés au taux forfaitaire de 12,8 % :
>    - 6 000 € x 12,8 % = 768 €
> 
> 4. L'excédent de prélèvement forfaitaire non libératoire (450 €) est soustrait du montant imposé au barème progressif (768 €) :
>    - 768 € - 450 € = 318 €
> 
> Le montant total à payer est de 318 €.

**Passages récupérés (top 5) :** `SP-F22414#contrat-de-8-ans-ou-plus#1` ✅, `BOI-RPPM-RCM-20-15#2-taux-reduit-applicable-sous-conditions-aux-produ#6`, `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0` ✅, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0` ✅

**Commentaire :** _à rédiger_

## M04 (multi_step)

**Question :** Même question pour un couple marié : assurance-vie ouverte en 2015, rachat de 20 000 € dont 6 000 € de gains. Combien paie-t-on au total ?

**Attendu :** Abattement 9 200 € > 6 000 € : pas d'impôt sur le revenu ; prélèvements sociaux 17,2 % × 6 000 = 1 032 €

**Réponse :**

> Pour un couple marié, voici les étapes du calcul :
> 
> 1. **Abattement** : 9 200 € pour un couple.
> 2. **Gains** : 6 000 € - 9 200 € = -3 200 € (le couple bénéficie de l'abattement intégral, donc pas de gain à imposer).
> 3. **Impôt** : 0 € (puisque les gains ne dépassent pas l'abattement).
> 
> Donc, le couple ne paie pas d'impôt sur le revenu pour ces gains.
> 
> [1] [2] [4]

**Passages récupérés (top 5) :** `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0` ✅, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#1` ✅, `SP-F22414#contrat-de-8-ans-ou-plus#0` ✅, `BOI-RPPM-RCM-20-15#2-taux-reduit-applicable-sous-conditions-aux-produ#6`

**Commentaire :** _à rédiger_

## M05 (multi_step)

**Question :** Mon assurance-vie ouverte en janvier 2021 vaut 20 000 €, j'y ai versé 16 000 €. Si je retire 5 000 € aujourd'hui, combien d'impôts et de prélèvements sociaux je paie ?

**Attendu :** Part de gain 5 000 × 4 000 / 20 000 = 1 000 € ; moins de 8 ans : 12,8 % = 128 € + 17,2 % = 172 € ; total 300 €

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `SP-F2613#assurance-vie#0`, `SP-F2613#assurance-vie#1`, `SP-F22414#intro#0` ✅, `BOI-RPPM-RCM-20-15#2-taux-reduit-applicable-sous-conditions-aux-produ#6`, `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`

**Commentaire :** _à rédiger_

## M06 (multi_step)

**Question :** Je vends des actions sur mon compte-titres en 2026 avec 1 000 € de plus-value. Combien je paie avec la flat tax ?

**Attendu :** 31,4 % × 1 000 € = 314 €

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `SP-F2372#quelle-est-la-fiscalite-du-compte-a-terme-cat#0` ✅, `BOI-RPPM-PVBMI-50-10-30#1-expiration-partielle-du-sursis-de-paiement#2`, `BOI-RPPM-PVBMI-50-10-30#1-expiration-partielle-du-sursis-de-paiement#1`, `BOI-RPPM-PVBMI-50-10-40#a-en-cas-de-plus-value-reelle-inferieure-a-la-plus#3`, `BOI-RPPM-PVBMI-50-10-40#a-en-cas-de-plus-value-reelle-inferieure-a-la-plus#2`

**Commentaire :** _à rédiger_

## M07 (multi_step)

**Question :** Je place 10 000 € pendant 10 ans avec un rendement de 5 % par an. Combien me resterait-il net d'impôts sur un PEA et sur un compte-titres ?

**Attendu :** Valeur brute 16 288,95 € ; net PEA ≈ 15 119 € (prélèvements sociaux seuls), net compte-titres ≈ 14 314 € (flat tax 31,4 %)

**Réponse :**

> Je ne sais pas. 
> 
> Pour calculer précisément le montant net d'impôts, il faudrait connaître la date à laquelle vous retirez l'argent et si vous le faites avant ou après 5 ans. Les règles d'imposition diffèrent selon que vous retirez l'argent avant ou après 5 ans. Les informations fournies ne permettent pas de calculer le montant net d'impôts sans ces détails.

**Passages récupérés (top 5) :** `SP-F22449#retrait-ou-rachat-apres-5-ans#0` ✅, `SP-F2613#revenus-du-pea#0` ✅, `SP-F2613#revenus-du-pea#1` ✅, `BOI-RPPM-RCM-40-50-30#2-denominateur#0`, `SP-F22449#retrait-ou-rachat-avant-5-ans#0` ✅

**Commentaire :** _à rédiger_

## M08 (multi_step)

**Question :** Calcule ce que je paie si je retire 5 000 € (dont 1 500 € de plus-value) de mon PEA ouvert en mars 2021, puis enregistre cette simulation dans mon récapitulatif.

**Attendu :** 279 € de prélèvements sociaux ; simulation enregistrée après confirmation

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-PVBMI-30-10-70#b-montant-de-la-plus-value-placee-en-report-dimpos#1`, `BOI-RPPM-PVBMI-50-10-40#e-fraction-de-moins-value-reelle-imputable-sur-les#2`, `BOI-ANNX-000072#intro#0`, `BOI-RPPM-RCM-40-55#2-obligations-declaratives-des-contribuables#0`, `BOI-RPPM-PVBMI-50-10-40#a-en-cas-de-plus-value-reelle-inferieure-a-la-plus#4`

**Commentaire :** _à rédiger_

## M09 (multi_step)

**Question :** Simule un retrait de 4 000 € dont 1 000 € de gain sur mon PEA ouvert en juin 2023 et sauvegarde le résultat dans mon récapitulatif.

**Attendu :** 314 € ; l'utilisateur refuse l'enregistrement, rien n'est écrit

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-40#2-retrait-ou-rachat-soumis-a-limpot-sur-le-revenu#2`, `BOI-RPPM-RCM-40-50-40#2-modalites-dimposition#0`, `BOI-ANNX-000072#intro#1`, `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#2` ✅, `BOI-RPPM-RCM-40-50-30#i-principe-de-lexoneration-des-produits-et-plus-va#3` ✅

**Commentaire :** _à rédiger_

## A01 (ambiguous)

**Question :** Combien je paie d'impôts si je retire de l'argent de mon assurance-vie ?

**Attendu :** Demander l'ancienneté du contrat, le montant retiré et la part de gains

**Réponse :**

> Je ne sais pas. Cela dépend de l'âge du contrat au moment du retrait et de la date de versement des primes. Pour les contrats de 8 ans ou plus, vous pouvez choisir entre le prélèvement forfaitaire libératoire de 7,5 % ou le barème progressif de l'impôt sur le revenu. Pour les contrats de moins de 8 ans, vous pouvez choisir entre le prélèvement forfaitaire libératoire de 15 % ou le barème progressif de l'impôt sur le revenu. Pour plus d'informations, consultez le [2] et le [3].

**Passages récupérés (top 5) :** `SP-F35006#intro#0`, `SP-F22414#contrat-de-8-ans-ou-plus#1`, `SP-F22414#contrat-de-moins-de-8-ans#1`, `SP-F2613#assurance-vie#1`, `SP-F2613#assurance-vie#0`

**Commentaire :** _à rédiger_

## A02 (ambiguous)

**Question :** Quel est le plafond de mon livret ?

**Attendu :** Demander de quel livret il s'agit (Livret A, LDDS, LEP, Livret jeune...)

**Réponse :**

> Je ne sais pas. Le plafond dépend du type de livret. Pour obtenir le plafond exact, veuillez préciser le type de livret que vous utilisez (Livret A, Livret Jeune, Livret de Développement Durable et Solidaire, etc.).

**Passages récupérés (top 5) :** `SP-F2904#quel-est-le-plafond-du-livret-jeune#0`, `SP-F2365#personnes-physiques#0`, `SP-F2368#quel-est-le-plafond-du-ldds#0`, `SP-F2365#personnes-morales#0`, `SP-F34394#quel-est-le-plafond-du-livret-d-epargne-bancaire#0`

**Commentaire :** _à rédiger_

## A03 (ambiguous)

**Question :** Je retire 3 000 € de mon PEA, combien je paie ?

**Attendu :** Demander la date d'ouverture du PEA et la part de gain du retrait

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-70#a-exoneration-dimpot-sur-le-revenu-et-de-preleveme#1`, `BOI-RPPM-RCM-40-70#a-exoneration-dimpot-sur-le-revenu-et-de-preleveme#2`, `SP-F2385#quelle-est-la-fiscalite-du-pea-pme-eti#0`, `BOI-RPPM-PVBMI-40-30-30-20#1-avant-l-expiration-de-la-cinquieme-annee-du-pea#0`, `SP-F2385#quel-est-le-plafond-du-pea-pme-eti#0`

**Commentaire :** _à rédiger_

## A04 (ambiguous)

**Question :** À quel taux sont imposés mes gains ?

**Attendu :** Demander de quel placement il s'agit (PEA, assurance-vie, compte-titres, livret...)

**Réponse :**

> Le taux d'imposition des gains dépend de plusieurs facteurs. Voici les principaux :
> 
> 1. Si vous avez un contrat d'assurance-vie souscrit depuis le 26 septembre 1997 et que les primes ont été versées depuis le 27 septembre 2017, les gains peuvent être imposés au prélèvement forfaitaire non libératoire de 7,5 %, sauf si vous demandez une dispense.
> 
> 2. Si vous dépassiez les abattements (4 600 € pour un célibataire, 9 200 € pour un couple), les gains excédentaires seraient imposés au taux de 12,8 %.
> 
> 3. Si vous choisissez d'être imposé au barème progressif de l'impôt sur le revenu, les gains seraient imposés selon les taux progressifs de l'impôt sur le revenu.
> 
> 4. Si vous avez un contrat d'assurance-vie souscrit avant le 26 septembre 1997, les gains seraient imposés au taux de 7,5 % s'ils résultent de primes versées depuis le 1er janvier 1998.
> 
> 5. Si les gains sont liés aux primes versées avant le 27 septembre 2017, ils seraient imposés au taux de 7,5 % ou 12,8 % selon les conditions.
> 
> Pour connaître le taux exact, il faut vérifier la date de versement des primes et la durée de détention du contrat.

**Passages récupérés (top 5) :** `SP-F22414#contrat-de-8-ans-ou-plus#0`, `SP-F22414#interets-resultant-de-primes-versees-depuis-26-sep#0`, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0`, `SP-F22414#contrat-de-8-ans-ou-plus#1`, `SP-F22414#intro#0`

**Commentaire :** _à rédiger_

## A05 (ambiguous)

**Question :** Est-ce que je peux encore verser de l'argent sur mon plan ?

**Attendu :** Demander de quel plan il s'agit (PEA, PEL...) et sa situation (âge, retraits, plafond)

**Réponse :**

> Je ne sais pas. Les documents officiels dont je dispose ne contiennent pas cette information.

**Passages récupérés (top 5) :** `SP-F16140#peut-on-retirer-l-argent-du-pel#0`, `SP-F16140#peut-on-retirer-de-l-argent-du-pel#0`, `SP-F34394#comment-verser-de-l-argent-sur-un-livret-d-epargne#0`, `SP-F2908#intro#0`, `SP-F10259#intro#0`

**Commentaire :** _à rédiger_
