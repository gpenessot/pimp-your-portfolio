# 03 · Optimisation des prix e-commerce

> Maximiser le chiffre d'affaires (+15 %) sans perdre de volume en modélisant l'élasticité-prix par segment.

---

## Problématique

- **Contexte** : Une marketplace e-commerce fixe ses prix manuellement sans mesurer la sensibilité à la hausse ou aux promotions.
- **Défi** : Estimer la demande en fonction du prix, de la catégorie, de la saisonnalité et des avis produits.
- **Objectif** : Identifier les catégories sous-tarifées ou trop remisées pour viser **+10 à +15 % de CA simulé** à volume maîtrisé.

---

## Données

- **Source principale** : [Brazilian E-Commerce Public Dataset by Olist - Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Volume** : ~100 000 commandes, 32 000 produits, 9 tables relationnelles (commandes, items, produits, avis, vendeurs, clients)
- **Enrichissement devises (BRL → EUR/USD)** : [Frankfurter API](https://frankfurter.dev/) (gratuit, open source, HTTPS, sans clé API, taux historiques et live de la BCE)
- **Features clés** : prix, frais de port, catégorie produit, score d'avis, délai de livraison, saisonnalité, géolocalisation

---

## Architecture technique

```mermaid
flowchart TD
    A[Olist CSV\nFrankfurter API] --> B[Modélisation\nDuckDB · Polars]
    B --> C[Élasticité\nscikit-learn · XGBoost]
    C --> D[Optimisation\nscipy.optimize]
    D --> E[Simulateur PM\nStreamlit · Plotly]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Élasticité par segment** | Estimée sur le top 10 catégories | Distinguer produits élastiques vs inélastiques |
| **Simulation CA** | Scénario +10 % CA validé | Avec contrainte de marge et de baisse de volume max |
| **Simulateur interactif** | Utilisable par un PM | Sliders de prix + impact volume/CA/marge en direct |
| **Validation** | Protocole de test A/B simulé | Taille d'échantillon, durée et puissance statistique |

---

## Stack technique

- **Data** : Python 3.11+, DuckDB, Polars (ou pandas), PostgreSQL (optionnel)
- **ML & Optimisation** : scikit-learn, XGBoost, scipy (`scipy.optimize`)
- **Visualisation** : Streamlit, Plotly (ou Power BI / Tableau Public)
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
03-price-optimization-ecommerce/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── notebooks/            # EDA, analyse élasticité log-log
├── src/
│   ├── ingestion.py      # Chargement Olist + taux Frankfurter API
│   ├── demand_model.py   # Modèle de demande par catégorie
│   └── optimizer.py      # Optimisation sous contraintes (scipy)
├── app/                  # Simulateur Streamlit pour Product Managers
├── tests/                # Tests unitaires (contraintes prix/marge)
└── data/                 # Fichiers Olist (non versionnés)
```

---

## Livrables clés

1. **Modèle relationnel propre** (jointure des tables Olist dans DuckDB + conversion historique BRL/EUR via Frankfurter).
2. **Estimation d'élasticité-prix** par catégorie (régression log-log + modèle non linéaire XGBoost).
3. **Moteur d'optimisation** (`scipy.optimize`) maximisant le CA ou la marge sous bornes métier.
4. **Simulateur interactif Streamlit** permettant aux Product Managers de tester un scénario de pricing.
5. **Design de test A/B** (calcul de puissance, garde-fous business, durée minimale).

---

## Ressources

- [Brazilian E-Commerce Public Dataset (Olist) - Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- [Frankfurter API — Taux de change BCE gratuits](https://frankfurter.dev/)
- [DuckDB Documentation](https://duckdb.org/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-03-hard-mode) · Tu construis le simulateur avec Streamlit ? [Streamlit Unleashed](https://www.mes-formations-data.fr/formation/streamlit-unleashed?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-03-streamlit)
