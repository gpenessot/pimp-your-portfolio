# 10 · Supply chain analytics

> Optimiser les niveaux de stock et la fiabilité logistique pour réduire ruptures (15 %) et surstocks (30 %).

---

## Problématique

- **Contexte** : Le distributeur subit **15 % de ruptures de stock** et **30 % de surstocks**, générant des retards de livraison et une immobilisation de trésorerie.
- **Coût** : Ventes perdues + coûts de stockage estimés à **5M€/an**.
- **Objectif** : Mettre en place le pilotage supply chain (ABC/XYZ, taux de service, délais), prévoir la demande par catégorie et calculer le stock de sécurité optimal.

---

## Données

- **Source principale** : [DataCo Smart Supply Chain for Big Data Analysis - Kaggle](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
- **Volume** : ~180 519 lignes de commandes réelles sur 3 ans, 53 variables
- **Features clés** : ventes, quantité, catégorie produit, mode d'expédition, délai prévu vs réel (`Days for shipping (real)` vs `scheduled`), statut livraison, zone géographique, marge
- **Enrichissement** : simulateur Python de niveaux de stock journaliers et réapprovisionnements par entrepôt

---

## Architecture technique

```mermaid
flowchart TD
    A[DataCo CSV\nSim. Stocks] --> B[Analytics SQL\nDuckDB · Polars]
    B --> C[Forecasting\nStatsForecast · LightGBM]
    C --> D[Stock Sécurité\nABC/XYZ · EOQ]
    D --> E[Rapports & Ops\nGreat Tables · Streamlit]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Segmentation ABC/XYZ** | Matrice 3×3 complète | Prioriser la politique de stock par valeur (CA) et variabilité |
| **Prévision demande** | Benchmark backtesté (StatsForecast vs baseline) | Mesurer le gain réel en WAPE / MAE par catégorie |
| **Stock de sécurité & point de commande** | Formule liée au taux de service cible (95 %) | Calculer l'économie simulée sur ruptures et surstocks |
| **Restitution Ops** | Tableaux [Great Tables](https://posit-dev.github.io/great-tables/) + app Streamlit | Lisibles par une direction Supply Chain |

---

## Stack technique

- **Analytics** : Python 3.11+, [DuckDB](https://duckdb.org/), Polars
- **Forecasting** : [StatsForecast (Nixtla)](https://nixtlaverse.nixtla.io/statsforecast/index.html) (rapide sur des centaines de séries SKU/catégories), LightGBM
- **Visualisation & Rapports** : [Great Tables](https://posit-dev.github.io/great-tables/), Plotly, Streamlit
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
10-supply-chain-analytics/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── notebooks/            # Analyse retards livraison, saisonnalité, ABC/XYZ
├── src/
│   ├── metrics.py        # KPIs DuckDB (OTIF, taux de service, rotation)
│   ├── forecasting.py    # Prévisions multi-séries avec StatsForecast
│   └── inventory.py      # Stock de sécurité, point de commande, EOQ
├── app/                  # Dashboard Streamlit + rapports Great Tables
├── tests/                # Tests calculs stock de sécurité & ABC/XYZ
└── data/                 # Dataset DataCo (non versionné)
```

---

## Livrables clés

1. **Tableau de bord KPIs Supply Chain** : OTIF (*On-Time In-Full*), taux de retard par mode d'expédition, rotation des stocks.
2. **Matrice ABC/XYZ** couplant contribution au chiffre d'affaires et volatilité de la demande.
3. **Prévisions de demande** multi-séries avec StatsForecast (et validation temporelle glissante).
4. **Calculateur de stock de sécurité & point de commande** simulant la réduction des ruptures et du surstock.
5. **Rapport exécutif** formaté avec Great Tables et/ou dashboard Streamlit.

---

## Ressources

- [DataCo Smart Supply Chain Dataset - Kaggle](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
- [DuckDB Documentation](https://duckdb.org/)
- [StatsForecast (Nixtla) Documentation](https://nixtlaverse.nixtla.io/statsforecast/index.html)
- [Great Tables Documentation](https://posit-dev.github.io/great-tables/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux que ton portfolio déclenche des entretiens ? Découvre [Portfolio Impactant](https://www.mes-formations-data.fr/formation/portfolio-impactant?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-10-portfolio) · Tu préfères un accompagnement 1:1 sous contrainte ? [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-10-hard-mode)
