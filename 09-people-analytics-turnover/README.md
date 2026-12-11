# 09 · People analytics : prédiction du turnover

> Prédire et prévenir les départs (25 % de turnover, 50k€/départ) avec un modèle explicable et un plan d'action RH concret.

---

## Problématique

- **Contexte** : L'entreprise subit **25 % de turnover annuel** contre 15 % sur le marché.
- **Coût** : Chaque départ coûte environ **50k€** (recrutement, onboarding, perte de productivité).
- **Objectif** : Identifier les facteurs clés de départ et détecter les profils à risque 3 mois avant pour ramener le turnover vers 18 %.

---

## Données

- **Source principale** : [IBM HR Analytics Employee Attrition - Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- **Benchmark marché salaires** : [Adzuna API](https://developer.adzuna.com/) (gratuit avec clé API, salaires réels extraits d'offres d'emploi)
- **Volume** : 1 470 employés, 35 variables
- **Target** : `Attrition` (`Yes`/`No`, ~16 % de départs)
- **Facteurs clés** : satisfaction, heures supplémentaires (`OverTime`), salaire, ancienneté, années depuis dernière promotion, distance domicile-travail

---

## Architecture technique

```mermaid
flowchart TD
    A[IBM HR CSV\nAdzuna API] --> B[Stats & EDA\nPolars · DuckDB]
    B --> C[ML Explicable\nscikit-learn · SHAP]
    C --> D[Dashboard RH\nStreamlit · Plotly]
    D --> E[Actions\nAlertes · Plan RH]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **ROC-AUC** | > 0.85 | Bonne discrimination sur un petit dataset déséquilibré |
| **Explicabilité** | SHAP global + local par profil | Les équipes RH ont besoin de *pourquoi*, pas d'une boîte noire |
| **Tests statistiques** | Chi², Mann-Whitney / t-test, ANOVA | Valider les écarts avant d'entraîner le moindre modèle |
| **Éthique & RGPD** | Audit des biais sensibles | Vérifier que le modèle ne discrimine pas (genre, âge, statut marital) |

---

## Stack technique

- **Data & Stats** : Python 3.11+, Polars, DuckDB, scipy
- **ML & Explicabilité** : scikit-learn (Logistic Regression, Random Forest / Gradient Boosting dans un `Pipeline`), [SHAP](https://shap.readthedocs.io/)
- **Visualisation & Deploy** : Streamlit, Plotly, [Streamlit Community Cloud](https://streamlit.io/cloud)
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
09-people-analytics-turnover/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── notebooks/            # EDA, tests statistiques, audit d'équité
├── src/
│   ├── benchmark.py      # Client Adzuna API (écart salaire vs marché)
│   ├── modeling.py       # Pipeline sklearn + cross-validation stratifiée
│   └── explain.py        # Calcul valeurs SHAP globales et individuelles
├── app/                  # Dashboard Streamlit RH (simulateur "what-if")
├── tests/                # Tests pipeline et absence de leakage
└── data/                 # Dataset Kaggle (non versionné)
```

---

## Livrables clés

1. **Analyse statistique** des principaux facteurs d'attrition (tests d'hypothèses + p-values).
2. **Enrichissement salaires marché** via l'API Adzuna pour calculer un ratio salaire interne / marché.
3. **Modèle explicable** validé par cross-validation stratifiée avec analyse SHAP et audit de biais.
4. **Dashboard Streamlit RH** permettant de simuler l'impact d'une action (augmentation, réduction des heures sup, mobilité).

---

## Ressources

- [IBM HR Analytics Employee Attrition - Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- [Adzuna API — Offres et salaires marché](https://developer.adzuna.com/)
- [SHAP Documentation](https://shap.readthedocs.io/)
- [Streamlit Community Cloud](https://streamlit.io/cloud)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux déployer une app Streamlit production-ready (OAuth, CSS, Docker) ? [Streamlit Unleashed](https://www.mes-formations-data.fr/formation/streamlit-unleashed?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-09-streamlit) · Tu veux une revue de code humaine chaque semaine ? [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-09-hard-mode)
