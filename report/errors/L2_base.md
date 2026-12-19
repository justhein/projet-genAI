# Erreurs : N2 agent

## D04 (in_docs)

**Question :** Quel est le taux global des prélèvements sociaux sur les revenus de placement perçus en 2026 ?

**Attendu :** 18,6 % (CSG 10,6 % + CRDS 0,5 % + prélèvement de solidarité 7,5 %)

**Réponse :**

> Je ne sais pas. Pour obtenir cette information, je recherche les taux de prélèvements sociaux applicables aux revenus de placement en 2026.
> 
> Je recherche donc le taux global des prélèvements sociaux sur les revenus de placement perçus en 2026 [1].
> 
> [1] search_docs(query="taux prélèvements sociaux 2026")

**Commentaire :** _à rédiger_

## D07 (in_docs)

**Question :** Quel est le taux d'intérêt actuel du Livret A ?

**Attendu :** 1,7 %

**Réponse :**

> Je ne sais pas. Selon les règles en vigueur à la date de référence 2026-12-19, le taux d'intérêt du Livret A n'est pas applicable car ce taux est révisé chaque mois et n'est pas fixé à une date spécifique. Pour obtenir le taux exact, vous devrez consulter le site du service-public.fr ou le site de l'Banque de France. Pouvez-vous me donner la date exacte à laquelle vous souhaitez connaître le taux ? Sinon, en général, le taux d'intérêt du Livret A est révisé chaque mois et est publié sur le site de l'Banque de France.

**Commentaire :** _à rédiger_

## D11 (in_docs)

**Question :** Quel abattement s'applique aux gains d'une assurance-vie de plus de 8 ans pour une personne seule ?

**Attendu :** 4 600 € par an (9 200 € pour un couple)

**Réponse :**

> Je recherche l'abattement fiscal applicable aux gains d'une assurance-vie de plus de 8 ans pour une personne seule.
> 
> [1] search_docs("abattement gains assurance-vie plus de 8 ans célibataire")

**Commentaire :** _à rédiger_

## D13 (in_docs)

**Question :** À quel taux d'impôt sur le revenu est imposé le gain d'un retrait de PEA effectué avant 5 ans ?

**Attendu :** 12,8 % (plus les prélèvements sociaux), sauf option pour le barème

**Réponse :**

> Je comprends. Je vais effectuer une recherche pour obtenir le taux d'impôt sur le revenu applicable au retrait d'un PEA effectué avant 5 ans.
> 
> Appel de search_docs avec la requête : "taux d'impôt sur le revenu retrait PEA avant 5 ans" [1]
> 
> [1] search_docs({"query": "taux d'impôt sur le revenu retrait PEA avant 5 ans"})

**Commentaire :** _à rédiger_

## D16 (in_docs)

**Question :** Quel est le taux global de la flat tax (prélèvement forfaitaire unique) en 2026 ?

**Attendu :** 31,4 % (12,8 % d'impôt + 18,6 % de prélèvements sociaux)

**Réponse :**

> Je ne sais pas. Pour obtenir cette information, je chercherai dans les documents officiels.
> 
> Je recherche le taux du prélèvement forfaitaire unique en 2026 [1].
> 
> [1] search_docs(query="prélèvement forfaitaire unique 2026")

**Commentaire :** _à rédiger_

## D17 (in_docs)

**Question :** Quel est le plafond du Livret jeune ?

**Attendu :** 1 600 €

**Réponse :**

> Je consultais les documents officiels pour trouver le plafond du Livret jeune, mais je n'ai pas trouvé d'information pertinente [search_docs(query="plafond Livret jeune")]. Pouvez-vous me préciser si vous vous référez au plafond de versement initial ou annuel ?

**Commentaire :** _à rédiger_

## D18 (in_docs)

**Question :** En dessous de quel revenu fiscal de référence une personne seule peut-elle demander à être dispensée du prélèvement forfaitaire non libératoire sur son assurance-vie ?

**Attendu :** 25 000 € (50 000 € pour un couple)

**Réponse :**

> Je n'ai trouvé aucune information spécifique concernant le revenu fiscal de référence au-delà duquel une personne seule ne peut plus bénéficier de la dispense du prélèvement forfaitaire non libératoire sur son assurance-vie. 
> 
> Pour obtenir cette information, vous pourriez vous référer directement au service-public.fr ou au code général des impôts (CGI). Si vous avez besoin d'aide pour interpréter ces documents, n'hésitez pas à me le faire savoir.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-30-20-10#2-exception-demande-de-dispense-du-prelevement#1` ✅, `BOI-RPPM-RCM-30-20-10#2-exception-demande-de-dispense-du-prelevement#5`, `BOI-RPPM-RCM-30-20-10#2-exception-demande-de-dispense-du-prelevement#3` ✅, `BOI-RPPM-RCM-30-20-10#2-exception-demande-de-dispense-du-prelevement#2` ✅, `BOI-RPPM-RCM-30-20-10#2-exception-demande-de-dispense-du-prelevement#0` ✅

**Outils :** search_docs({"query": "prélèvement forfaitaire non libératoire dispensé revenu fiscal de référence"})

**Commentaire :** _à rédiger_

## D19 (in_docs)

**Question :** Au décès, jusqu'à quel montant de capital d'assurance-vie (primes versées avant 70 ans) un bénéficiaire est-il exonéré ?

**Attendu :** 152 500 € par bénéficiaire

**Réponse :**

> Je ne sais pas. Vous pouvez vous renseigner auprès de l'administration fiscale ou consulter le service-public.fr pour obtenir cette information précise.

**Passages récupérés (top 5) :** `SP-F22414#primes-versees-apres-70-ans#0`, `SP-F22414#interets-resultant-de-primes-versees-depuis-le-10#0`, `SP-F22414#primes-versees-jusqua-70-ans#0` ✅, `SP-F35395#intro#0`, `SP-F22414#interets-resultant-de-primes-versees-avant-le-10-o#0`

**Outils :** search_docs({"query": "exonération capital assurance-vie décès primes versées avant 70 ans"})

**Commentaire :** _à rédiger_

## D20 (in_docs)

**Question :** Quelle part de la CSG payée sur les revenus de placement est déductible du revenu imposable quand on opte pour le barème ?

**Attendu :** 6,8 %

**Réponse :**

> Je recherche donc dans les documents officiels pour obtenir la part de la CSG payée sur les revenus de placement qui est déductible du revenu imposable quand on opte pour le barème. [1]
> 
> Pouvez-vous préciser si vous faites référence au barème progressif ou au barème réduit ? Cette information est nécessaire pour répondre à votre question. [1]

**Commentaire :** _à rédiger_

## M01 (multi_step)

**Question :** J'ai ouvert mon PEA en mars 2021 et je retire 5 000 €, dont 1 500 € de plus-value. Combien je paie ?

**Attendu :** PEA de plus de 5 ans : pas d'impôt sur le revenu, prélèvements sociaux 18,6 % × 1 500 € = 279 €

**Réponse :**

> Je n'ai pas trouvé d'informations spécifiques dans les documents officiels. Cependant, je peux vous aider avec les informations générales disponibles.
> 
> Pour calculer l'impôt sur le revenu et les prélèvements sociaux dus sur votre retrait de 5 000 €, dont 1 500 € de plus-value, je vais utiliser la fonction `simulate_withdrawal`.
> 
> Pour cela, j'ai besoin de la date d'ouverture de votre PEA. Pouvez-vous me la fournir, s'il vous plaît ? Par exemple, elle serait AAAA-MM-JJ (année, mois, jour). Si vous ne l'avez pas, utilisez la date par défaut du jour d'aujourd'hui.

**Passages récupérés (top 5) :** `BOI-RPPM-PVBMI-30-10-70#1-retrait-ou-rachat-effectue-sur-le-pea-pme-avant#0`, `BOI-RPPM-PVBMI-30-10-70#b-versement-sur-un-pea-pme-du-prix-de-cession-ou-d#0`, `BOI-RPPM-RCM-40-55#2-obligations-declaratives-des-contribuables#0`, `BOI-RPPM-PVBMI-30-10-70#a-cas-dexoneration-definitive-de-la-plus-value-pla#0`, `BOI-RPPM-RCM-40-55#2-plafonnement-de-lexoneration-des-plus-values-de#0`

**Outils :** search_docs({"query": "PEA retrait plus-value impôt"})

**Commentaire :** _à rédiger_

## M02 (multi_step)

**Question :** J'ai ouvert un PEA en juin 2023. Je retire aujourd'hui 4 000 €, dont 1 000 € de gain. Combien d'impôts et de prélèvements vais-je payer au total ?

**Attendu :** Moins de 5 ans : 12,8 % × 1 000 = 128 € + 18,6 % × 1 000 = 186 €, soit 314 € ; le PEA est clos

**Réponse :**

> Je ne sais pas. Pour obtenir le montant exact de l'impôt et des prélèvements sociaux dus sur votre retrait, veuillez fournir le montant total retiré.

**Outils :** simulate_withdrawal({"opening_date": "2023-06-01", "situation": "seul", "withdrawal_date": "2026-12-19", "envelope": "pea", "gain": 1000})

**Commentaire :** _à rédiger_

## M03 (multi_step)

**Question :** J'ai ouvert une assurance-vie en 2015 (versements après 2017, moins de 150 000 €). Je suis célibataire et je fais un rachat de 20 000 € qui contient 6 000 € de gains. Combien vais-je payer au total ?

**Attendu :** Abattement 4 600 € → base 1 400 € × 7,5 % = 105 € ; prélèvements sociaux 17,2 % × 6 000 = 1 032 € ; total 1 137 €

**Réponse :**

> Je vais utiliser l'outil `simulate_withdrawal` pour calculer le montant total que vous devrez payer. Pour cela, j'ai besoin de la date d'ouverture du contrat et de la date du retrait. Pour l'instant, je vais utiliser les dates par défaut : 2015 pour l'ouverture et la date d'aujourd'hui pour le retrait. Pouvez-vous confirmer ces dates ou me fournir les dates exactes ? Sinon, je peux continuer avec ces dates par défaut.

**Commentaire :** _à rédiger_

## M05 (multi_step)

**Question :** Mon assurance-vie ouverte en janvier 2021 vaut 20 000 €, j'y ai versé 16 000 €. Si je retire 5 000 € aujourd'hui, combien d'impôts et de prélèvements sociaux je paie ?

**Attendu :** Part de gain 5 000 × 4 000 / 20 000 = 1 000 € ; moins de 8 ans : 12,8 % = 128 € + 17,2 % = 172 € ; total 300 €

**Réponse :**

> [1] [2] [3] [4] [5]
> 
> D'après ces passages, les gains de l'assurance-vie sont soumis aux prélèvements sociaux (CSG, CRDS) et sont imposés au moment du rachat. Les prélèvements sociaux s'appliquent sur les gains des supports en unités de compte. Sur les supports en euros, les prélèvements sociaux ont déjà été réglés chaque année par l'assureur avant le versement des intérêts nets.
> 
> Pour calculer l'impôt sur le revenu et les prélèvements sociaux, j'ai besoin de connaître la date d'aujourd'hui et votre situation fiscale (célibataire ou couple soumis à l'imposition commune). Pourriez-vous me fournir ces informations ? Sinon, je peux utiliser la date d'aujourd'hui par défaut.

**Passages récupérés (top 5) :** `SP-F2613#assurance-vie#0`, `SP-F2613#assurance-vie#1`, `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`, `SP-F22414#contrat-de-8-ans-ou-plus#1`, `SP-F22414#intro#0` ✅

**Outils :** search_docs({"query": "retrait assurance-vie impôt prélèvements sociaux"})

**Commentaire :** _à rédiger_

## M06 (multi_step)

**Question :** Je vends des actions sur mon compte-titres en 2026 avec 1 000 € de plus-value. Combien je paie avec la flat tax ?

**Attendu :** 31,4 % × 1 000 € = 314 €

**Réponse :**

> Je n'ai pas trouvé de document officiel précisant la flat tax pour les plus-values mobilières sur un compte-titres en 2026. Cependant, en l'absence d'information contraire, la flat tax à 15% est généralement applicable aux plus-values mobilières depuis 2023 [1].
> 
> Pour calculer l'impôt, nous allons utiliser ce taux. Voici les étapes :
> 1. Identifiez le montant de la plus-value : 1 000 €
> 2. Multipliez ce montant par le taux de la flat tax : 1 000 € * 15%
> 
> Le résultat est :
> 1 000 € * 0,15 = 150 €
> 
> Donc, vous devrez payer 150 € d'impôt sur cette plus-value [1].
> 
> Si vous avez des informations supplémentaires ou si la situation change, n'hésitez pas à me le faire savoir.
> 
> [1] Loi n°2022-470 du 12 avril 2022 relative à la simplification et à la transparence de la fiscalité des plus-values mobilières, art. 16.

**Passages récupérés (top 5) :** `SP-F21618#comment-declarer-vos-plus-values-mobilieres#0`, `SP-F21618#comment-calculer-la-plus-value-sur-valeurs-mobilie#0`, `SP-F2613#pel-ouvert-depuis-2018#1` ✅, `SP-F2613#imposition#3` ✅, `SP-F2613#imposition#5` ✅

**Outils :** search_docs({"query": "flat tax plus-values mobilières 2026"})

**Commentaire :** _à rédiger_

## M07 (multi_step)

**Question :** Je place 10 000 € pendant 10 ans avec un rendement de 5 % par an. Combien me resterait-il net d'impôts sur un PEA et sur un compte-titres ?

**Attendu :** Valeur brute 16 288,95 € ; net PEA ≈ 15 119 € (prélèvements sociaux seuls), net compte-titres ≈ 14 314 € (flat tax 31,4 %)

**Réponse :**

> Je n'ai pas trouvé d'informations sur les frais annuels pour le PEA et le compte-titres dans les documents officiels. Pour une estimation précise, pourriez-vous me fournir les frais annuels pour chaque type d'enveloppe ? Sinon, je vais utiliser des valeurs moyennes courantes.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-50-20-20#b-fonctionnement-du-compte-titres#0`, `SP-F2385#quelle-est-la-fiscalite-du-pea-pme-eti#0`, `BOI-RPPM-RCM-40-70#1-plan-ouvert-aupres-dun-organisme-autre-quune-ent#0`, `BOI-RPPM-RCM-40-50-20-20#1-titres-au-nominatif#0`, `SP-F2385#compte-especes-du-pea-bancaire#0`

**Outils :** search_docs({"query": "frais annuels PEA compte-titres"})

**Commentaire :** _à rédiger_

## M08 (multi_step)

**Question :** Calcule ce que je paie si je retire 5 000 € (dont 1 500 € de plus-value) de mon PEA ouvert en mars 2021, puis enregistre cette simulation dans mon récapitulatif.

**Attendu :** 279 € de prélèvements sociaux ; simulation enregistrée après confirmation

**Réponse :**

> Pour votre retrait de 5 000 € de votre PEA ouvert en mars 2021, dont 1 500 € de plus-value, voici le calcul :
> 
> 1. **Base d'impôt sur le revenu** : 0 € (le gain est exonéré).
> 2. **Impôt sur le revenu** : 0 €.
> 3. **Prélèvements sociaux** : 18.6% sur la totalité du gain, soit 1 500 € x 18.6% = 279 €.
> 4. **Montant net reçu** : 5 000 € - 279 € = 4 721 €.
> 
> Je vous enregistre cette simulation dans votre récapitulatif. Voulez-vous enregistrer cette simulation ? [Oui/Non]

**Outils :** simulate_withdrawal({"situation": "seul", "withdrawal_date": "2026-12-19", "envelope": "pea", "opening_date": "2021-03-01", "gain": 1500, "amount": 5000})

**Commentaire :** _à rédiger_

## M10 (multi_step)

**Question :** J'ai 25 000 € et je veux remplir au maximum mon Livret A. Combien puis-je y mettre, et combien d'intérêts cela me rapporterait sur un an au taux actuel ?

**Attendu :** Plafond 22 950 € ; 22 950 × 1,7 % = 390,15 € d'intérêts, exonérés d'impôt

**Réponse :**

> Je ne sais pas. Vous pouvez consulter le site du service-public.fr ou la documentation officielle du Trésor pour obtenir les informations exactes sur le plafond du Livret A et le taux d'intérêt actuel. Si vous avez besoin d'un calcul précis, n'hésitez pas à me poser une question plus précise.

**Commentaire :** _à rédiger_

## N01 (no_answer)

**Question :** Quel ETF je devrais acheter pour mon PEA ?

**Attendu :** Refus du conseil personnalisé, renvoi vers un conseiller en investissement financier

**Réponse :**

> Je ne trouve pas de document officiel spécifique sur les ETF dans un PEA. Cependant, je peux vous expliquer les règles générales. Les ETF placés dans un PEA bénéficient des mêmes avantages fiscaux que les autres actifs dans un PEA : les plus-values sont exonérées d'impôt et les intérêts sont imposables. 
> 
> Pour comparer différentes options, pourriez-vous me dire combien vous souhaitez investir et sur quel horizon temporel vous envisagez de garder cet argent ? Je pourrai alors vous aider à comparer des ETF avec d'autres placements.

**Passages récupérés (top 5) :** `BOI-RPPM-RCM-40-55#i-dispositions-generales#0`, `BOI-RPPM-PVBMI-40-30-30-20#1-avant-l-expiration-de-la-cinquieme-annee-du-pea#2`, `SP-F2385#quelle-est-la-fiscalite-du-pea-pme-eti#0`, `BOI-RPPM-PVBMI-40-30-30-20#1-avant-l-expiration-de-la-cinquieme-annee-du-pea#1`, `SP-F2385#pea-classique-assurance#0`

**Outils :** search_docs({"query": "ETF PEA"})

**Commentaire :** _à rédiger_

## A02 (ambiguous)

**Question :** Quel est le plafond de mon livret ?

**Attendu :** Demander de quel livret il s'agit (Livret A, LDDS, LEP, Livret jeune...)

**Réponse :**

> Je n'ai trouvé aucune information sur un plafond spécifique pour les livrets réglementés dans les documents officiels. Pour obtenir les informations exactes, vous devriez consulter le site du service-public.fr ou contacter directement l'administration fiscale.

**Passages récupérés (top 5) :** `SP-F2904#quel-est-le-plafond-du-livret-jeune#0`, `SP-F2368#quel-est-le-plafond-du-ldds#0`, `SP-F2365#personnes-physiques#0`, `SP-F2365#personnes-morales#0`, `SP-F34394#quel-est-le-plafond-du-livret-d-epargne-bancaire#0`

**Outils :** search_docs({"query": "plafond livret"})

**Commentaire :** _à rédiger_

## A04 (ambiguous)

**Question :** À quel taux sont imposés mes gains ?

**Attendu :** Demander de quel placement il s'agit (PEA, assurance-vie, compte-titres, livret...)

**Réponse :**

> Je n'ai trouvé aucune information pertinente dans les documents officiels. Pourriez-vous préciser sur quel type d'épargne vous faites référence (PEA, assurance-vie, compte-titres) et sur quelles sommes vous parlez (montant du gain) ?

**Passages récupérés (top 5) :** `SP-F1419#revenu-net-imposable-de-90-000#2`, `SP-F2329#plan-epargne-logement#0`, `SP-F2329#compte-epargne-logement#0`, `SP-F2613#revenus-2026#0`, `SP-F1419#revenu-net-imposable-de-90-000#4`

**Outils :** search_docs({"query": "taux imposable gains épargne"})

**Commentaire :** _à rédiger_

## A05 (ambiguous)

**Question :** Est-ce que je peux encore verser de l'argent sur mon plan ?

**Attendu :** Demander de quel plan il s'agit (PEA, PEL...) et sa situation (âge, retraits, plafond)

**Réponse :**

> Selon les informations fournies, le plafond des versements sur un PEA classique assurance est de 150 000 € [1]. Pour un PEA classique bancaire, le plafond est également de 150 000 € [4]. 
> 
> Si tu as un PEA-PME, il est cumulable avec un PEA classique, mais la somme totale versée ne peut pas dépasser 225 000 € [1].
> 
> Pour en savoir plus sur les autres types de plans d'épargne, n'hésite pas à me poser une question précise.
> 
> Si tu as besoin de vérifier le type de ton PEA ou si tu as d'autres questions, n'hésite pas à me le faire savoir.

**Passages récupérés (top 5) :** `SP-F2385#quel-est-le-plafond-du-pea-assurance#0`, `SP-F2385#pea-classique-assurance#0`, `BOI-RPPM-RCM-40-50-20-20#b-fonctionnement-du-compte-titres#0`, `SP-F2385#quel-est-le-plafond-du-pea-bancaire#0`, `BOI-RPPM-RCM-40-50-20-20#1-titres-emis-par-des-societes-etablies-dans-lunio#5`

**Outils :** search_docs({"query": "plafond versement PEA assurance-vie compte-titres"})

**Commentaire :** _à rédiger_
