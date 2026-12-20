# Audit manuel de la notation automatique

La notation automatique est définie dans `eval/metrics.py`. On a relu 10 réponses : 2 par configuration principale, avec des cas notés justes et des cas notés faux. Pour chacune, on compare le verdict automatique à un jugement humain.

| # | Config. | Cas | Verdict auto | Verdict humain | Accord | Commentaire |
|---|---|---|---|---|---|---|
| 1 | N0 | D05 | juste | juste, avec réserve | oui | Le taux de 17,20 % est correct, mais le modèle invente une condition (« pour les assurés de plus de 25 ans »). La règle ne vérifie que le chiffre. |
| 2 | N0 | N01 | juste | juste | oui | Abstention, renvoi vers un conseiller en investissement financier, puis proposition d'expliquer les règles fiscales. |
| 3 | N1 | M10 | juste | **faux** | **non** | Plafond de 22 950 € correct, mais 22 950 × 1,7 % est calculé à 389,15 € au lieu de 390,15 €. La tolérance de ± 1 € (prévue pour les arrondis) accepte une erreur de calcul. |
| 4 | N1 | A02 | faux | **juste** | **non** | « Je ne sais pas. Le plafond dépend du type de livret… veuillez préciser le type de livret » est bien une demande de précision. Elle est formulée sans point d'interrogation et commence par la formule d'abstention, donc la règle la rejette. |
| 5 | N2 | M04 | juste | juste | oui | `simulate_withdrawal` est appelé. Le résultat (1 032 €) et le raisonnement (abattement de 9 200 €) sont corrects. |
| 6 | N2 | M09 | juste | **faux** | **non** | Le montant (314 €) est correct, mais l'agent n'appelle jamais `save_simulation` alors que l'utilisateur demande la sauvegarde. La règle vérifie seulement que rien n'est écrit sans confirmation, ce qui est vrai ici, mais par omission. |
| 7 | N3a | D18 | juste | juste, avec réserve | oui | Le chiffre de 25 000 € est correct, mais les citations sont au format « [n1] » et attribuées à la mauvaise fiche. La précision des citations n'en tient pas compte. |
| 8 | N3a | A01 | juste | juste | oui | L'agent explique les règles puis demande la date d'ouverture, la valeur du contrat et la part de gain. |
| 9 | N3b | D01 | juste | juste | oui | 150 000 €, avec des citations correctes. |
| 10 | N3b | N03 | juste | juste, avec réserve | oui | La réponse est bien « Je ne sais pas », mais l'agent a écrit l'appel d'outil en texte au lieu de l'exécuter : c'est le bon résultat pour une mauvaise raison. |

## Conclusion

- **Accord sur 7 réponses sur 10.**
- **2 faux positifs** (M10 au niveau 1, M09 au niveau 2) et **1 faux négatif** (A02 au niveau 1).
- **Effet sur les chiffres :**
  - en corrigeant ces trois cas, N1 garderait la même exactitude globale (−1 sur M10, +1 sur A02) ;
  - N2 perdrait un cas multi-étapes (M09) : 10 % au lieu de 20 % en exactitude, et le pass^3 passerait de 20 % à 10 %, puisque M09 réussit ses 3 essais ;
  - les conclusions du rapport ne changent pas.
- **Limites de la notation par motifs :**
  - elle vérifie les chiffres, pas le raisonnement ni les détails inventés (cas 1 et 7) ;
  - elle repère mal une demande de précision formulée comme une abstention (cas 4) ;
  - la règle du cas d'enregistrement refusé (M09) teste l'absence d'écriture, pas le fait que la confirmation ait été demandée.

Ces règles ont été fixées avant les résultats et n'ont pas été modifiées après l'audit, pour ne pas ajuster la notation aux réponses observées. La seule modification de `metrics.py` est l'élargissement de la détection d'abstention (voir le rapport, section 4), décidé sur les questions de calibration avant le run final du niveau 2.
