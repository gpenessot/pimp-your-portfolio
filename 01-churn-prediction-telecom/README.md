# 01 · Prédiction de churn client (télécoms)

> Identifier les clients à risque 3 mois avant leur départ pour lancer des actions de rétention ciblées.

---

## Problématique

- **Contexte** : L'entreprise de télécommunications perd **25 % de ses clients chaque année**.
- **Coût** : Le coût d'acquisition d'un nouveau client (CAC) est **5× plus élevé** que la rétention.
- **Objectif** : Identifier les clients à risque **3 mois avant** leur départ pour lancer des campagnes de rétention rentables.
- **Impact attendu** :
  - Réduction du churn de 25 % → 18 % (-28 %)
  - Économie annuelle : 2M€ (sur une base opérateur de ~140k clients)
  - ROI campagne de rétention : **5:1**

---

## Données

- **Source** : [Telco Customer Churn - IBM (Kaggle)](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **Volume** : 7 043 clients, 21 colonnes (`WA_Fn-UseC_-Telco-Customer-Churn.csv`)
- **Features clés** :
  - Démographie : `SeniorCitizen`, `Partner`, `Dependents`
  - Services : `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `TechSupport`, `StreamingTV`
  - Contrat : `Contract`, `MonthlyCharges`, `TotalCharges`, `tenure`
  - Target : `Churn` (`Yes`/`No`)
- **Enrichissement optionnel** : simuler un flux d'événements clients récents avec [Faker](https://faker.readthedocs.io/).

```bash
# Option 1 : Kaggle CLI (nécessite une clé API Kaggle)
kaggle datasets download -d blastchar/telco-customer-churn -p data/raw --unzip

# Option 2 : Téléchargement manuel
# https://www.kaggle.com/datasets/blastchar/telco-customer-churn
# Placer WA_Fn-UseC_-Telco-Customer-Churn.csv dans data/raw/
```

---

## Architecture technique

```mermaid
flowchart TD
    A[Kaggle CSV] --> B[Feature Engineering\npandas · ColumnTransformer]
    B --> C[ML Pipeline\nscikit-learn · XGBoost]
    C --> D[API\nFastAPI · Docker]
    D --> E[Dashboard\nStreamlit · Plotly]
```

---

## Structure du projet

Ce dossier fournit un **starter propre et testé** (`[inclus]`) pour démarrer sur de bonnes bases, et liste les briques **à construire toi-même** (`[à créer]`) :

```text
01-churn-prediction-telecom/
├── README.md                          # [inclus] Cahier des charges
├── pyproject.toml                     # [inclus] Dépendances uv + config Ruff/Pytest
├── .gitignore                         # [inclus]
├── src/
│   ├── __init__.py                    # [inclus]
│   ├── config.py                      # [inclus] Chemins, hyperparamètres, seuils
│   ├── feature_engineering.py         # [inclus] Features métier + ColumnTransformer sans leakage
│   ├── data_loader.py                 # [à créer] Chargement et validation du CSV
│   ├── model_trainer.py               # [à créer] Pipeline sklearn + XGBoost + MLflow
│   └── predictor.py                   # [à créer] Inférence modèle + SHAP
├── tests/
│   └── test_feature_engineering.py    # [inclus] Tests unitaires du prétraitement
├── data/                              # [à créer] raw/ et processed/ (non versionnés)
├── notebooks/                         # [à créer] 01_eda.ipynb, 02_modeling.ipynb
├── api/                               # [à créer] main.py, schemas.py (/predict, /health)
├── dashboards/                        # [à créer] streamlit_app.py
├── models/                            # [à créer] Artefacts sérialisés (non versionnés)
├── Dockerfile                         # [à créer] Image API
└── docker-compose.yml                 # [à créer] Orchestration locale
```

---

## Démarrage rapide

### 1. Installer l'environnement avec `uv`

```bash
# Depuis ta copie du dossier 01-churn-prediction-telecom
uv sync

# Vérifier que le starter passe les tests et le linter
uv run pytest
uv run ruff check .
```

### 2. Télécharger le dataset

Place `WA_Fn-UseC_-Telco-Customer-Churn.csv` dans `data/raw/` (voir section **Données**).

### 3. Construire ton MVP étape par étape

1. **EDA** : crée `notebooks/01_eda.ipynb` pour analyser le déséquilibre (~26,5 % de churn), les valeurs blanches de `TotalCharges` (`tenure == 0`) et les corrélations.
2. **Entraînement** : crée `src/model_trainer.py` en combinant `prepare_features_and_target` + `build_preprocessor` + `XGBClassifier` dans un `Pipeline` scikit-learn, avec suivi **MLflow**.
3. **API** : expose `/health` et `/predict` dans `api/main.py` (`uv run uvicorn api.main:app --reload --port 8000`).
4. **Dashboard** : crée `dashboards/streamlit_app.py` (`uv run streamlit run dashboards/streamlit_app.py`) avec explicabilité **SHAP**.
5. **Containerisation & CI** : ajoute un `Dockerfile`, un `docker-compose.yml` et un workflow GitHub Actions (`pytest` + `ruff`).

Exemple de requête attendue sur ton endpoint `/predict` une fois l'API implémentée :

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "tenure": 12,
    "MonthlyCharges": 70.5,
    "TotalCharges": 846.0,
    "Contract": "Month-to-month",
    "InternetService": "Fiber optic"
  }'
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Recall Churn** | > 80 % | Minimiser les clients perdus non détectés (faux négatifs) |
| **Precision** | > 70 % | Limiter les fausses alertes (coût des campagnes inutiles) |
| **F1-Score** | > 0.75 | Équilibre recall / precision |
| **Latence API** | < 100 ms | Temps réel pour intégration CRM |
| **Qualité code** | `pytest` + `ruff` verts en CI | Standard production-ready |

---

## Stack technique

- **ML** : Python 3.11+, pandas, numpy, scikit-learn, XGBoost, imbalanced-learn, SHAP
- **MLOps** : MLflow, Docker
- **API** : FastAPI, uvicorn, Pydantic
- **Visualisation** : Streamlit, Plotly, seaborn, matplotlib
- **Qualité & Dev** : uv, Ruff, pytest, GitHub Actions

---

## Bonnes pratiques intégrées dans ce starter

### Feature engineering sans pièges (`src/feature_engineering.py`)

- Conversion sûre de `TotalCharges` (compatible pandas 3.0 Copy-on-Write, sans `inplace=True`).
- Comptage réel des services souscrits (`InternetService != "No"` inclus, et pas uniquement `== "Yes"`).
- `pd.cut` avec `bins=[-1, 12, 24, 60, float("inf")]` pour éviter les `NaN` quand `tenure == 0`.
- Encodage catégoriel déporté dans `build_preprocessor(X)` (`OneHotEncoder(handle_unknown="ignore")`) pour ne jamais fitter sur le jeu de test.

### Gestion du déséquilibre sans data leakage

Le dataset contient **26,5 % de churn** contre **73,5 % de non-churn**. Attention au piège classique des portfolios juniors : **ne jamais appliquer SMOTE avant le `train_test_split`** (sinon des observations synthétiques fuient dans la validation).

```python
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

from src.feature_engineering import build_preprocessor, prepare_features_and_target

X, y = prepare_features_and_target(df)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# Option A (souvent suffisante avec XGBoost) : scale_pos_weight sans oversampling
# Option B : SMOTE encapsulé dans un Pipeline (appliqué uniquement pendant fit sur X_train)
pipeline = ImbPipeline(
    steps=[
        ("preprocess", build_preprocessor(X_train)),
        ("smote", SMOTE(random_state=42)),
        ("model", XGBClassifier(max_depth=6, learning_rate=0.1, random_state=42)),
    ]
)
pipeline.fit(X_train, y_train)
```

---

## Métriques business (calcul ROI)

```python
# Hypothèses campagne rétention
n_clients_at_risk = 1_000
true_churn_rate = 0.80           # Précision parmi les clients ciblés
retention_campaign_success = 0.30  # 30 % effectivement retenus
customer_ltv = 500               # Valeur vie moyenne d'un client conservé (€)
campaign_cost_per_client = 20    # Coût offre / contact (€)

clients_saved = n_clients_at_risk * true_churn_rate * retention_campaign_success  # 240
revenue_saved = clients_saved * customer_ltv                                      # 120 000 €
campaign_cost = n_clients_at_risk * campaign_cost_per_client                      # 20 000 €
roi = (revenue_saved - campaign_cost) / campaign_cost                             # 500 % (5:1)

print(f"Clients sauvés : {clients_saved:.0f}")
print(f"Revenu sauvé   : {revenue_saved:,.0f} €")
print(f"ROI net        : {roi:.0%} ({roi:.1f}:1)")
```

---

## Déploiement

### Docker

```bash
docker build -t churn-api .
docker run -p 8000:8000 churn-api
```

### Streamlit Community Cloud

1. Pousse ton dépôt perso sur GitHub.
2. Connecte le dépôt sur [Streamlit Community Cloud](https://streamlit.io/cloud).
3. Sélectionne `dashboards/streamlit_app.py`.

---

## Ressources

- **Dataset** : [Telco Customer Churn - Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **Pipelines propres** : [scikit-learn — Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html)
- **Analyse de survie (pour aller plus loin)** : [Lifelines — Introduction to Survival Analysis](https://lifelines.readthedocs.io/en/latest/Survival%20Analysis%20intro.html)
- **Explicabilité** : [SHAP Documentation](https://shap.readthedocs.io/)

---

## Checklist

- [ ] Télécharger le dataset Kaggle dans `data/raw/`
- [ ] Lancer `uv sync && uv run pytest && uv run ruff check .`
- [ ] Compléter le notebook EDA
- [ ] Implémenter `src/model_trainer.py` avec `Pipeline` + MLflow
- [ ] Atteindre Recall > 80 % et Precision > 70 %
- [ ] Créer l'API FastAPI (`/health`, `/predict`) et mesurer la latence < 100 ms
- [ ] Ajouter le dashboard Streamlit avec SHAP values
- [ ] Dockeriser l'application et ajouter une CI GitHub Actions verte
- [ ] Déployer l'app et documenter les résultats obtenus dans ce README

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

## Licence

MIT License — Libre d'utilisation pour ton portfolio.

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine sur ton projet ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-01-hard-mode) · Besoin d'aller plus vite sur l'app Streamlit ? [Streamlit Unleashed](https://www.mes-formations-data.fr/formation/streamlit-unleashed?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-01-streamlit)
