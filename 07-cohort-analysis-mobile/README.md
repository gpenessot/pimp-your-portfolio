# 07 · Analyse de cohortes d'une application mobile

> Comprendre pourquoi 60 % des utilisateurs décrochent après J+1 et formuler des actions concrètes pour remonter la rétention.

---

## Problématique

- **Contexte** : Une application mobile perd **près de 60 % de ses utilisateurs dès J+1** et peine à convertir en utilisateurs récurrents à J+7.
- **Défi** : Mesurer l'impact d'une friction d'onboarding (porte de progression) et segmenter les profils d'engagement.
- **Objectif** : Identifier les leviers produit prioritaires pour améliorer la rétention et appuyer la décision du Product Manager par des tests statistiques rigoureux.

---

## Données

- **Source principale** : [Mobile Games A/B Testing - Cookie Cats (Kaggle)](https://www.kaggle.com/datasets/mursideyarkin/mobile-games-ab-testing-cookie-cats)
- **Volume** : 90 189 utilisateurs réels (`userid`, `version` gate_30 vs gate_40, `sum_gamerounds`, `retention_1`, `retention_7`)
- **Enrichissement** : générateur Python de séquences d'événements datés (`install`, `session`, `purchase`, `churn`) calibré sur les distributions réelles pour construire des matrices de cohortes J+1..J+30 et des courbes de survie

---

## Architecture technique

```mermaid
flowchart TD
    A[Cookie Cats CSV\nEvent Generator] --> B[Cohortes\nPolars · DuckDB]
    B --> C[Survie & A/B\nLifelines · scipy]
    C --> D[Segmentation\nK-means]
    D --> E[Rapport Interactif\nMarimo · Plotly]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Test A/B (gate_30 vs gate_40)** | Test statistique + bootstrap documentés | Décision produit chiffrée (p-value, intervalle de confiance, taille d'effet) |
| **Matrices de cohortes** | Heatmaps rétention J+1 à J+30 | Lecture immédiate de la décroissance par canal/cohorte |
| **Segmentation** | 3 à 4 personas clairs | Recommandations ciblées (onboarding, power users, à risque) |
| **Rapport interactif** | Notebook Marimo reproductible | Lisible et exécutable sans cellules hors ordre |

---

## Stack technique

- **Data & Cohortes** : Python 3.11+, [Polars](https://pola.rs/), DuckDB
- **Statistiques & Survie** : [lifelines](https://lifelines.readthedocs.io/en/latest/Survival%20Analysis%20intro.html) (Kaplan-Meier, Cox), scipy, scikit-learn (K-means)
- **Visualisation & Rapport** : [Marimo](https://marimo.io/), Plotly, seaborn
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
07-cohort-analysis-mobile/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── src/
│   ├── event_generator.py # Génération d'events réalistes calibrés
│   ├── ab_testing.py      # Tests z/chi2 + bootstrap sur Cookie Cats
│   └── cohorts.py         # Calcul matrices de rétention & survival
├── reports/
│   └── retention_report.py # Notebook Marimo interactif
├── tests/                # Tests calculs rétention & intégrité cohortes
└── data/                 # Dataset Kaggle (non versionné)
```

---

## Livrables clés

1. **Analyse A/B complète** de l'expérience Cookie Cats (incluant le traitement des outliers extrêmes dans `sum_gamerounds`).
2. **Matrices de cohortes et courbes de survie** (Kaplan-Meier par segment d'acquisition / version).
3. **Segmentation comportementale** identifiant au moins 3 groupes utilisateurs distincts.
4. **Notebook Marimo interactif** avec recommandations priorisées pour le Product Manager.

---

## Ressources

- [Mobile Games A/B Testing - Cookie Cats (Kaggle)](https://www.kaggle.com/datasets/mursideyarkin/mobile-games-ab-testing-cookie-cats)
- [Lifelines — Introduction to Survival Analysis](https://lifelines.readthedocs.io/en/latest/Survival%20Analysis%20intro.html)
- [Marimo — Reactive Python Notebooks](https://marimo.io/)
- [Polars Documentation](https://pola.rs/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux que ton portfolio déclenche des entretiens ? Découvre [Portfolio Impactant](https://www.mes-formations-data.fr/formation/portfolio-impactant?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-07-portfolio) · Tu préfères un accompagnement 1:1 sous contrainte ? [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-07-hard-mode)
