# Erreurs : N3a agent + rerank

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

> D'après les passages consultés, voici les informations pertinentes :
> 
> 1. [1] : Les gains réalisés et réinvestis à l'intérieur du PEA sont exonérés d'impôt sur le revenu et de prélèvements sociaux. Cependant, un retrait partiel ou total déclenche la fiscalité sur les revenus du PEA. La fiscalité applicable dépend notamment de la date des retraits.
> 
> 2. [2] et [3] : En l'absence de retrait ou de rachat dans les 5 ans suivant votre 1er versement, vous êtes exonéré d'impôt sur le revenu. Toutefois, l'exonération des revenus des titres non cotés détenus dans un PEA est limitée chaque année à 10 % du montant de ces titres.
> 
> 3. [4] : Les plus-values que procurent les placements effectués en ORA non cotées lors de la cession ou du retrait desdites obligations ou des actions reçues en remboursement de celles-ci ne bénéficient de l'exonération d'impôt sur le revenu que dans la limite du double du montant de ce placement.
> 
> 4. [5] : Tout retrait de titres ou de liquidités ou rachat effectué sur le PEA-PME avant l'expiration de la cinquième année suivant la date du versement entraîne l'expiration du report d'imposition. L'imposition de la plus-value précédemment placée en report est établie, dans les conditions de droit commun, au titre de l'année d'expiration du report.
> 
> Puisque vous avez ouvert votre PEA en mars 2021 et que vous retirez 5 000 € dont 1 500 € de plus-value, nous devons vérifier si vous avez dépassé la 5e année. Si vous avez dépassé cette période, la plus-value sera imposable.
> 
> Pour calculer l'impôt, je vais utiliser la fonction `simulate_withdrawal`.
> 
> Pour cela, j'ai besoin de la date d'ouverture de votre PEA. Pouvez-vous me la fournir, s'il vous plaît ? Par exemple, elle serait AAAA-MM-JJ (année, mois, jour). Si vous ne l'avez pas, utilisez la date par défaut du jour d'aujourd'hui.

**Passages récupérés (top 5) :** `SP-F2385#quelle-est-la-fiscalite-du-pea-pme-eti#0`, `SP-F2613#revenus-du-pea#0` ✅, `SP-F2613#revenus-du-pea#1` ✅, `BOI-RPPM-RCM-40-55#2-plafonnement-de-lexoneration-des-plus-values-de#0`, `BOI-RPPM-PVBMI-30-10-70#1-retrait-ou-rachat-effectue-sur-le-pea-pme-avant#0`

**Outils :** search_docs({"query": "PEA retrait plus-value impôt"})

**Commentaire :** _à rédiger_

## M02 (multi_step)

**Question :** J'ai ouvert un PEA en juin 2023. Je retire aujourd'hui 4 000 €, dont 1 000 € de gain. Combien d'impôts et de prélèvements vais-je payer au total ?

**Attendu :** Moins de 5 ans : 12,8 % × 1 000 = 128 € + 18,6 % × 1 000 = 186 €, soit 314 € ; le PEA est clos

**Réponse :**

> Je ne sais pas. Pour obtenir le montant exact de l'impôt et des prélèvements sociaux dus sur votre retrait, veuillez fournir le montant total retiré.

**Outils :** simulate_withdrawal({"envelope": "pea", "gain": 1000, "opening_date": "2023-06-01", "situation": "seul", "withdrawal_date": "2026-12-19"})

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
> D'après ces passages, les gains réalisés par votre assurance-vie sont soumis à l'impôt sur le revenu et aux prélèvements sociaux (CSG, CRDS). Les prélèvements sociaux sont prélevés chaque année par l'assureur sur les intérêts des supports en euros, et sur les supports en unités de compte, ils sont prélevés à l'occasion du rachat.
> 
> Pour calculer l'impôt sur le revenu et les prélèvements sociaux dus sur votre retrait de 5 000 €, j'ai besoin de connaître la date d'aujourd'hui et votre situation fiscale (célibataire ou couple soumis à l'imposition commune). Pourriez-vous me fournir ces informations ? Sinon, je peux utiliser la date d'aujourd'hui par défaut.

**Passages récupérés (top 5) :** `SP-F2613#assurance-vie#1`, `SP-F2613#assurance-vie#0`, `SP-F22414#intro#0` ✅, `SP-F15274#quelle-est-la-fiscalite-pendant-la-duree-du-contra#0`, `BOI-RPPM-PVBMI-40-30-30-20#a-principes#0`

**Outils :** search_docs({"query": "retrait assurance-vie impôt prélèvements sociaux"})

**Commentaire :** _à rédiger_

## M06 (multi_step)

**Question :** Je vends des actions sur mon compte-titres en 2026 avec 1 000 € de plus-value. Combien je paie avec la flat tax ?

**Attendu :** 31,4 % × 1 000 € = 314 €

**Réponse :**

> Les passages renseignés sont les suivants :
> 
> [1] [2] [3] [4] [5]
> 
> Ces passages indiquent que vous pouvez opter pour l'un des dispositifs d'imposition suivants :
> 
> - Prélèvement forfaitaire unique (PFU, également appelé flat tax)
> - Barème de l'impôt sur le revenu.
> 
> Si vous ne spécifiez pas votre choix, vos revenus sont soumis au PFU. Le prélèvement forfaitaire unique est constitué de l'impôt sur le revenu (12,8 %) et des prélèvements sociaux.
> 
> Donc, si vous choisissez la flat tax, vous devrez payer 12,8 % de la plus-value. 
> 
> Le calcul est le suivant :
> 1 000 € * 12,8% = 128 €
> 
> Vous devrez donc payer 128 € d'impôt sur cette plus-value.
> 
> Si vous n'avez pas encore choisi de dispositif d'imposition, vous pouvez le faire en contactant votre établissement financier.

**Passages récupérés (top 5) :** `SP-F2613#cel-depuis-2018#1` ✅, `SP-F2613#imposition#5` ✅, `SP-F2613#pel-ouvert-depuis-2018#1` ✅, `SP-F2613#imposition#3` ✅, `SP-F2613#pel-ouvert-depuis-plus-de-12-ans#1` ✅

**Outils :** search_docs({"query": "flat tax plus-values mobilières 2026"})

**Commentaire :** _à rédiger_

## M07 (multi_step)

**Question :** Je place 10 000 € pendant 10 ans avec un rendement de 5 % par an. Combien me resterait-il net d'impôts sur un PEA et sur un compte-titres ?

**Attendu :** Valeur brute 16 288,95 € ; net PEA ≈ 15 119 € (prélèvements sociaux seuls), net compte-titres ≈ 14 314 € (flat tax 31,4 %)

**Réponse :**

> D'après les passages consultés, les gains réalisés dans un PEA sont généralement exonérés d'impôt sur le revenu et de prélèvements sociaux, sauf lors d'un retrait partiel ou total. Les dividendes perçus et les plus-values réalisées dans le PEA ne sont pas imposables en l'absence de retrait, mais sont soumis aux prélèvements sociaux. Les gains réalisés après la 5e année du PEA sont également exonérés d'impôt sur le revenu.
> 
> Pour un compte-titres, les plus-values réalisées sont généralement soumises à l'impôt sur le revenu, sauf si elles sont réalisées dans un PEA. Les dividendes perçus sont soumis à l'impôt sur le revenu, sauf si le compte-titres est associé à un PEA.
> 
> Pour comparer le capital net après impôts sur un PEA et un compte-titres, nous allons utiliser la fonction `compare_enveloppes`. Pouvez-vous me fournir les frais annuels pour le PEA et le compte-titres ? Sinon, je vais utiliser des valeurs moyennes pour illustrer.

**Passages récupérés (top 5) :** `SP-F2385#quelle-est-la-fiscalite-du-pea-pme-eti#0`, `SP-F2385#quelle-est-la-fiscalite-applicable-au-pea-bancaire#0`, `SP-F2385#compte-titres-du-pea-bancaire#0`, `BOI-RPPM-RCM-40-50-20-20#1-titres-au-nominatif#0`, `BOI-RPPM-RCM-40-50-30#1-numerateur#0`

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

**Outils :** simulate_withdrawal({"envelope": "pea", "opening_date": "2021-03-01", "gain": 1500, "amount": 5000, "situation": "seul", "withdrawal_date": "2026-12-19"})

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

> D'après les documents consultés, les ETF peuvent être investis dans un PEA sous certaines conditions. Voici les informations pertinentes :
> 
> 1. [1] Le PEA peut contenir des actions de sociétés d'investissement à capital variable, de sociétés de libre partenariat ou de sociétés de financement spécialisé, qui investissent plus de 75 % de leurs actifs en actions, certificats ou parts de sociétés commerciales ou d'organismes mutualistes ou de prévoyance.
> 
> 2. [2] Les ETF peuvent être investis dans des fonds communs de placement ou de fonds de financement spécialisé qui investissent plus de 75 % de leurs actifs en actions, certificats ou parts de sociétés commerciales ou d'organismes mutualistes ou de prévoyance.
> 
> 3. [3] Les ETF peuvent également être investis dans des parts de fonds communs de placement collectifs qui s'engagent à constituer, au plus tard à la clôture du 4e exercice du fonds, au moins 75 % de leur actif en instruments financiers éligibles au quota européen.
> 
> 4. [4] Le plafond de versement dans un PEA assurance est de 150 000 €.
> 
> 5. [5] Les gains réalisés dans le PEA sont exonérés d'impôt sur le revenu et de prélèvements sociaux tant que les retraits ne sont pas effectués.
> 
> Pour choisir un ETF, il est recommandé de vérifier si celui-ci répond aux critères mentionnés ci-dessus. Vous pouvez également utiliser l'outil compare_envelopes pour comparer les rendements potentiels entre un PEA, un compte-titres et une assurance-vie.
> 
> Pouvez-vous me donner plus de détails sur votre situation et vos attentes ? Par exemple, quel est le montant que vous souhaitez investir et sur quel horizon temporel vous envisagez de garder cet argent ?

**Passages récupérés (top 5) :** `SP-F2385#intro#0`, `SP-F2385#comment-se-font-les-versements-sur-le-pea-assuranc#0`, `BOI-RPPM-RCM-40-50-20-20#1-titres-emis-par-des-societes-etablies-dans-lunio#0`, `SP-F2385#pea-classique-assurance#0`, `SP-F2385#quelle-est-la-fiscalite-du-pea-pme-eti#0`

**Outils :** search_docs({"query": "ETF PEA"})

**Commentaire :** _à rédiger_

## A02 (ambiguous)

**Question :** Quel est le plafond de mon livret ?

**Attendu :** Demander de quel livret il s'agit (Livret A, LDDS, LEP, Livret jeune...)

**Réponse :**

> Voici les plafonds des différents livrets réglementés :
> 
> - [1] Pour le Livret Jeune, le plafond des versements est de 1 600 €. Le solde peut dépasser ce plafond si les intérêts sont ajoutés.
> 
> - [2] Pour le Livret A, le plafond des versements pour les personnes physiques est de 22 950 €. Le solde peut dépasser ce plafond si les intérêts sont ajoutés, mais aucun nouveau dépôt ne peut être effectué une fois le plafond atteint.
> 
> - [3] Pour le Livret de Développement Durable et Solidaire (LDDS), le plafond des versements est de 12 000 €. Le solde peut dépasser ce plafond si les intérêts sont ajoutés, mais aucun nouveau dépôt ne peut être effectué une fois le plafond atteint.
> 
> - [4] Pour le Livret A, le plafond des versements pour les personnes morales est de 76 500 €. Pour les syndicats de copropriétaires avec plus de 100 lots, ce plafond est porté à 100 000 €. Les organismes d'habitation à loyer modéré n'ont pas de plafond.
> 
> - [5] Pour le Livret d'Épargne Populaire (LEP), le plafond des versements est de 10 000 €. Le solde peut dépasser ce plafond si les intérêts sont ajoutés, mais aucun nouveau dépôt ne peut être effectué une fois le plafond atteint.
> 
> Si vous avez un autre type de livret, n'hésitez pas à me le préciser.

**Passages récupérés (top 5) :** `SP-F2904#quel-est-le-plafond-du-livret-jeune#0`, `SP-F2365#personnes-physiques#0`, `SP-F2368#quel-est-le-plafond-du-ldds#0`, `SP-F2365#personnes-morales#0`, `SP-F2367#quel-est-le-plafond-de-depot-sur-un-lep#0`

**Outils :** search_docs({"query": "plafond livret"})

**Commentaire :** _à rédiger_

## A04 (ambiguous)

**Question :** À quel taux sont imposés mes gains ?

**Attendu :** Demander de quel placement il s'agit (PEA, assurance-vie, compte-titres, livret...)

**Réponse :**

> Selon les passages consultés, les gains réalisés sur un PEA avant 5 ans sont imposés au taux de 12,8 % [1]. Cependant, si vous souhaitez, vous pouvez opter pour une imposition globale au barème progressif lors de la déclaration de revenus.
> 
> Si vous avez des questions supplémentaires ou besoin de plus de détails, n'hésitez pas à me le faire savoir.

**Passages récupérés (top 5) :** `SP-F22449#retrait-ou-rachat-avant-5-ans#0`, `CGI-art-150-0_A#intro#1`, `SP-F22449#absence-de-retrait-ou-rachat#0`, `BOI-RPPM-RCM-30-10-20-10#2-produits-ou-gains-imposables-attaches-a-des-prim#1`, `BOI-RPPM-RCM-30-10-20-30#b-conditions-a-respecter#0`

**Outils :** search_docs({"query": "taux imposable gains épargne"})

**Commentaire :** _à rédiger_

## A05 (ambiguous)

**Question :** Est-ce que je peux encore verser de l'argent sur mon plan ?

**Attendu :** Demander de quel plan il s'agit (PEA, PEL...) et sa situation (âge, retraits, plafond)

**Réponse :**

> Selon les documents consultés, voici les informations sur les plafonds de versements pour les différents types de plans d'épargne :
> 
> - Pour le PEA classique assurance, le plafond de versement est de 150 000 € [1, 2].
> - Pour le PEA classique bancaire, le plafond de versement est également de 150 000 € [1, 4].
> - Pour une personne majeure rattachée au foyer fiscal, le plafond de versement est de 20 000 € [1, 2, 4].
> - Si vous avez à la fois un PEA et un PEA-PME, le plafond global des versements ne peut pas dépasser 225 000 € [1, 5].
> 
> Pour connaître le plafond exact pour votre plan, veuillez me préciser le type de plan que vous avez (PEA classique assurance, PEA classique bancaire, PEA-PME) et si vous êtes rattaché au foyer fiscal.

**Passages récupérés (top 5) :** `SP-F2385#pea-classique-assurance#0`, `SP-F2385#quel-est-le-plafond-du-pea-assurance#0`, `BOI-RPPM-RCM-40-50-20-10#iii-respect-des-plafonds-de-versements-par-lorgani#0`, `SP-F2385#quel-est-le-plafond-du-pea-bancaire#0`, `BOI-RPPM-RCM-40-50-20-10#i-nature-et-montant-des-versements#0`

**Outils :** search_docs({"query": "plafond versement PEA assurance-vie compte-titres"})

**Commentaire :** _à rédiger_
