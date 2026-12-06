# 03 · Optimisation des prix e-commerce

> Maximiser CA +15% sans perdre de volume via pricing dynamique.

## Problématique

**Contexte** : La marketplace veut maximiser son CA en ajustant les prix selon la demande.

**Objectif** : **+15% de CA** sans perdre de volume via élasticité prix.

## Données

- **Source** : [Brazilian E-Commerce - Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Volume** : 100k commandes, 32k produits
- **Features** : Prix, catégorie, reviews, géolocalisation

## Stack

- pandas, numpy (analyse)
- scikit-learn (modèle demande)
- scipy.optimize (optimisation prix)
- Power BI (dashboard PM)

## Livrables

1. Modèle d'élasticité prix par segment
2. Simulation +10% CA potentiel
3. Dashboard self-service Product Managers
4. Tests A/B simulés
