# 07 · Analyse de cohortes d'une application mobile

> Comprendre pourquoi 60% des utilisateurs partent après J+1 et améliorer la rétention.

## Problématique

**Contexte** : L'app mobile perd **60% des utilisateurs après J+1**.

**Objectif** : Comprendre les comportements et améliorer la rétention à 40%.

## Données

- **Source** : [Mobile App User Behavior - Kaggle](https://www.kaggle.com/datasets/daniilgorev/mobile-app-user-behavior-dataset)
- **Volume** : 100k users + events générés
- **Events** : Install, sessions, purchases, uninstall

## Stack

- Polars (analyse rapide)
- lifelines (survival analysis)
- Marimo (notebooks interactifs)
- plotly (viz)

## Livrables

1. Courbes de rétention par cohorte
2. Segmentation comportementale (K-means)
3. Recommandations actionnables
4. Notebook Marimo interactif
