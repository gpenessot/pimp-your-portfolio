# 05 · Prévision de consommation énergétique

> Prédire la demande électrique à H+1 et H+24 avec intervalles de confiance pour éviter 100k€/h de déséquilibre réseau.

---

## Problématique

- **Contexte** : Le gestionnaire de réseau doit équilibrer en permanence production et consommation d'électricité.
- **Coût** : Un écart de prévision important coûte jusqu'à **100k€/heure** (achat d'urgence, réserve, pénalités).
- **Objectif** : Prédire la demande électrique à **H+1 et H+24** avec un **MAPE < 3 %** et des intervalles de confiance calibrés.

---

## Données

- **Source historique (US)** : [Hourly Energy Consumption (PJM) - Kaggle](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption) (10+ ans de données horaires)
- **Alternative fraîche & temps réel (France)** : [Portail ODRÉ / RTE éCO2mix](https://odre.opendatasoft.com/) (données françaises récentes et temps réel)
- **Météo historique + prévisions** : [Open-Meteo API](https://open-meteo.com/) (gratuit en usage non commercial, **sans clé API et sans CB**, avec archive météo horaire alignable sur l'historique + forecast H+24)
- **Features clés** : consommation passée (lags H-1, H-24, H-168), moyennes glissantes, température, jours fériés, calendrier

---

## Architecture technique

```mermaid
flowchart TD
    A[Énergie + Météo\nOpen-Meteo API] --> B[Feature Eng.\nPolars · Lags]
    B --> C[Forecasting\nStatsForecast · LightGBM]
    C --> D[API Prédiction\nFastAPI · Docker]
    D --> E[Monitoring\nGrafana · Alertes]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **MAPE H+1** | < 3 % | Précision court terme critique pour le pilotage réseau |
| **Backtesting temporel** | Rolling origin CV | Zéro fuite temporelle (jamais de split aléatoire en séries temporelles) |
| **Intervalles de confiance** | Quantiles P10 / P50 / P90 | Permettre aux opérateurs d'anticiper les pics extrêmes |
| **API live** | Prédiction H+24 avec météo réelle | Endpoint FastAPI containerisé et testable |

---

## Stack technique

- **Data & Features** : Python 3.11+, Polars, DuckDB
- **Forecasting** : [StatsForecast (Nixtla)](https://nixtlaverse.nixtla.io/statsforecast/index.html) (modèles statistiques rapides type AutoETS / MSTL), LightGBM ou XGBoost (lags + météo exogène)
- **API & Cache** : FastAPI, `httpx`, Docker
- **Monitoring** : Grafana ou dashboard Streamlit / Plotly
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
05-energy-forecasting/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── notebooks/            # Saisonnalités, décomposition, backtesting
├── src/
│   ├── weather.py        # Client Open-Meteo (archive historique + forecast)
│   ├── features.py       # Lags, rolling windows, calendrier (Polars)
│   └── forecasting.py    # Baseline naïve, StatsForecast, LightGBM quantiles
├── api/                  # FastAPI (/forecast?horizon=24, /health)
├── tests/                # Tests anti-leakage temporel + contrat API
└── data/                 # Données énergétiques (non versionnées)
```

---

## Livrables clés

1. **Pipeline d'alignement énergie + météo historique** via Open-Meteo (sans trou temporel ni changement d'heure cassé).
2. **Feature engineering temporel** en Polars (lags, rolling stats, variables cycliques, jours fériés).
3. **Benchmark rigoureux par validation glissante** : baseline saisonnière (J-7) vs StatsForecast vs LightGBM (avec prédiction par quantiles).
4. **API FastAPI** servant la prévision H+1..H+24 à partir de la météo Open-Meteo live.
5. **Monitoring des erreurs** avec alerte quand le MAPE dérive au-dessus du seuil.

---

## Ressources

- [Hourly Energy Consumption - Kaggle](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption)
- [ODRÉ — Open Data Réseaux Énergies (RTE éCO2mix)](https://odre.opendatasoft.com/)
- [Open-Meteo API — Météo historique & prévisions gratuites](https://open-meteo.com/)
- [StatsForecast (Nixtla) Documentation](https://nixtlaverse.nixtla.io/statsforecast/index.html)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-05-hard-mode) · Besoin de boilerplates propres (`uv`, `Ruff`, Docker) ? [ShipData](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-05-shipdata)
