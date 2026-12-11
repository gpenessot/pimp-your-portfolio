# 12 · ETL open data gouvernement

> Data warehouse unifié avec `dlt` et DuckDB pour centraliser, valider et exposer des jeux de données publics français.

---

## Problématique

- **Contexte** : Les données publiques françaises sont riches mais dispersées sur plusieurs portails, avec des formats, encodages et schémas hétérogènes.
- **Défi** : Ingérer automatiquement des APIs et fichiers variés (CSV, JSON, Parquet, APIs REST), suivre l'évolution des schémas et garantir la qualité.
- **Objectif** : Construire un **mini data warehouse open data** reproductible en local (DuckDB), accompagné de contrôles qualité, d'une API unifiée et d'un portail d'exploration.

---

## Données

- **Sources publiques françaises** :
  - [data.gouv.fr — Référence API](https://guides.data.gouv.fr/api-de-data.gouv.fr/reference) (endpoint `/api/1/`)
  - [Portail API INSEE](https://portail-api.insee.fr/) (API Sirene, Melodi, BDM — création de compte gratuite)
  - [Opendatasoft Explore API v2](https://public.opendatasoft.com/api/v2/)
- **Volume** : 50+ datasets ou ressources publiques thématiques (démographie, immobilier DVF, énergie, transports, entreprises)
- **Formats** : CSV, JSON, Parquet, APIs REST paginées

---

## Architecture technique

```mermaid
flowchart TD
    A[Open Data\ndata.gouv · INSEE] --> B[Ingestion\ndlt · Python]
    B --> C[Transform & Qualité\nDuckDB · SQL]
    C --> D[Warehouse\nDuckDB · Parquet]
    D --> E[API & Portail\nFastAPI · Datasette]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Sources intégrées** | 3 portails distincts (10+ tables propres en MVP, extensible à 50+) | Prouver la généricité du pipeline d'ingestion |
| **Update automatisé** | Chargement incrémental quotidien | Reproductible via GitHub Actions ou cron |
| **Qualité données** | Contrôles schéma, complétude et unicité | Bloquer toute ingestion corrompue |
| **Exposition** | API FastAPI documentée (OpenAPI) + portail Datasette | Données immédiatement explorables |

---

## Stack technique

- **Ingestion** : Python 3.11+, **[dlt (data load tool)](https://dlthub.com/docs/intro)** (léger, code-first, gère pagination, normalisation JSON et évolution de schéma vers DuckDB — bien plus fluide qu'Airbyte sur un laptop)
- **Storage & SQL** : [DuckDB](https://duckdb.org/) (+ export SQLite si utilisé avec Datasette)
- **Qualité** : [Great Expectations](https://docs.greatexpectations.io/) ou tests SQL / Pydantic
- **API & Portail** : FastAPI, Strawberry GraphQL (optionnel), [Datasette](https://docs.datasette.io/)
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
12-etl-open-data-gouv/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── pipelines/
│   ├── datagouv_source.py # Source dlt pour data.gouv.fr
│   ├── insee_source.py    # Source dlt pour le Portail API INSEE
│   └── ods_source.py      # Source dlt pour Opendatasoft v2
├── sql/                  # Vues analytiques unifiées (communes, départements)
├── quality/              # Suites Great Expectations / checks qualité
├── api/                  # FastAPI + documentation OpenAPI
├── tests/                # Tests pagination, normalisation & qualité
└── data/                 # Base DuckDB & exports (non versionnés)
```

---

## Techniques clés

- **Ingestion déclarative avec `dlt`** : gestion automatique de la pagination, du state incrémental et de l'évolution de schéma.
- **Clés géographiques unifiées** : jointure propre par code INSEE commune / département (`COG`) entre plusieurs sources publiques.
- **Data Quality automatisée** : validation du schéma, taux de valeurs nulles et détection de rupture de volume à chaque run.

---

## Ressources

- [data.gouv.fr — Guide prise en main API](https://guides.data.gouv.fr/api-de-data.gouv.fr/prise-en-main)
- [data.gouv.fr — Référence API](https://guides.data.gouv.fr/api-de-data.gouv.fr/reference)
- [Portail API INSEE](https://portail-api.insee.fr/)
- [dlt (data load tool) Documentation](https://dlthub.com/docs/intro)
- [Great Expectations Docs](https://docs.greatexpectations.io/)
- [Datasette Docs](https://docs.datasette.io/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-12-hard-mode) · Besoin de boilerplates ETL Python modernes (`uv`, `Ruff`) ? [ShipData](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-12-shipdata)
