# Analyse des ventes en gros

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)
![Licence](https://img.shields.io/badge/Licence-MIT-2E7D32)

Analyse décisionnelle pour un commerce de gros : ventes, meilleurs clients, produits, dettes clients et prévision simple du mois suivant.

## Question métier

À partir de ventes notées dans des cahiers ou un fichier Excel, comment savoir rapidement :

- qui sont les meilleurs clients ;
- quels produits rapportent le plus ;
- quelles dettes surveiller ;
- quel chiffre d'affaires attendre le mois prochain ?

## Ce que fait le projet

- génère 18 mois de ventes synthétiques ;
- calcule le chiffre d'affaires, la marge et le panier moyen ;
- classe clients et produits ;
- signale les clients à dette élevée ;
- prévoit le mois suivant par moyenne mobile pondérée.

## Lancer

```bash
python3 src/analyse.py
python3 -m unittest discover -s tests
```

## Données

Données **synthétiques** de démonstration, sans aucun client réel. La même logique peut ensuite lire un export Excel ou CSV réel.

## Suite possible

- import Excel réel ;
- rapport mensuel PDF ;
- alertes de dettes anciennes ;
- prévision par ville et par produit.
