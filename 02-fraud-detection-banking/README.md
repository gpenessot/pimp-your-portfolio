# 02 · Détection de fraude bancaire en temps réel

> Détecter 95 % des fraudes en < 50 ms pour limiter 2M€ de pertes annuelles.

---

## Problématique

- **Contexte** : La banque subit **2M€ de pertes annuelles** dues à la fraude carte.
- **Défi** : Les transactions frauduleuses représentent **0,17 %** du volume mais **15 %** des pertes.
- **Objectif** : Détecter **95 % des fraudes** en **< 50 ms** par transaction sans bloquer massivement les clients légitimes.

---

## Données

- **Source** : [Credit Card Fraud Detection - Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- **Volume** : 284 807 transactions sur 2 jours
- **Features** : 28 variables anonymisées par PCA (`V1` à `V28`) + `Amount` + `Time`
- **Target** : `Class` (`0` = Normal, `1` = Fraude)
- **Déséquilibre** : 99,83 % normal / 0,17 % fraude (492 fraudes)
- **Enrichissement / simulation** : [Faker](https://faker.readthedocs.io/) pour simuler un flux temps réel avec identifiants clients/cartes (absents du CSV anonymisé)

---

## Architecture technique

```mermaid
flowchart TD
    A[CSV + Faker\nStream] --> B[Feature Eng.\npandas · sklearn]
    B --> C[ML Model\nXGBoost]
    C --> D[Scoring API\nFastAPI · Redis]
    D --> E[Monitoring\nPrometheus · Grafana]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Recall Fraude** | > 95 % | Capturer un maximum de vraies fraudes |
| **Precision** | > 90 % | Éviter de bloquer des clients légitimes |
| **PR-AUC** | > 0.85 | Bien plus pertinent que l'accuracy ou ROC-AUC sur 0,17 % de positifs |
| **Latence API** | < 50 ms (p95) | Décision temps réel au paiement |

---

## Stack technique

- **ML** : Python 3.11+, pandas, scikit-learn, XGBoost, imbalanced-learn
- **API & Cache** : FastAPI, uvicorn, Redis
- **Monitoring** : Prometheus + Grafana (ou dashboard Plotly/Streamlit en MVP)
- **Deploy & Qualité** : Docker, uv, Ruff, pytest

---

## Structure recommandée

```text
02-fraud-detection-banking/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── notebooks/            # EDA, comparaison modèles (PR-AUC, seuils)
├── src/                  # Pipeline sklearn, entraînement, simulateur stream
├── api/                  # FastAPI (/score, /health) + cache Redis
├── monitoring/           # Config Prometheus / Grafana
├── tests/                # Tests unitaires + test de charge latence
└── data/                 # Dataset Kaggle (non versionné)
```

---

## Techniques clés

- **Gestion du déséquilibre sans leakage** : split stratifié (ou temporel sur `Time`) **avant** tout rééchantillonnage (`scale_pos_weight`, SMOTE dans un `imblearn.Pipeline`, optimisation du seuil de décision selon le coût faux positif vs faux négatif).
- **Feature engineering sur le dataset brut** : transformation cyclique de `Time` (heure de la journée), `log1p(Amount)`, interactions sur les composantes PCA les plus discriminantes (`V14`, `V17`, `V12`, `V10`).
- **Feature engineering sur le flux simulé** : si tu ajoutes un générateur `user_id` / `card_id` avec Faker, tu peux ajouter des fenêtres glissantes (vélocité de transactions, écart au montant habituel) stockées dans Redis.

---

## Ressources

- [Credit Card Fraud Detection - Kaggle](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- [Imbalanced-learn Documentation](https://imbalanced-learn.org/)
- [scikit-learn — Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-02-hard-mode) · Besoin de boilerplates propres (`uv`, `Ruff`, Docker) ? [ShipData](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-02-shipdata)
