# 15 · Modern data stack local

> Une stack data moderne complète (ingestion → transformation dbt → orchestration → BI) tournant sur un laptop sans facture cloud.

---

## Problématique

- **Contexte** : Apprendre le Data Engineering moderne demande de manipuler des outils réels (ingestion incrémentale, dbt, orchestration, conteneurs), mais un environnement cloud peut vite coûter cher.
- **Défi** : Monter une architecture end-to-end reproductible en local, testée et documentée comme un vrai dépôt d'équipe.
- **Objectif** : Livrer une **modern data stack locale** démarrable via `docker compose up`, avec modélisation dbt (staging + marts), tests de données, lignage et couche BI.

---

## Données

- **NYC Taxi** : [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) (fichiers Parquet mensuels massifs, idéal pour tester les performances)
- **E-commerce** : [Brazilian E-Commerce (Olist) - Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **IoT simulé** : générateur Python d'événements pour simuler des arrivées quotidiennes incrémentales
- **Volume** : de quelques centaines de Mo en dev jusqu'à 10 Go+ pour benchmarker ta stack

---

## Architecture technique

```mermaid
flowchart TD
    A[NYC TLC · Olist\nParquet · CSV] --> B[Ingestion\ndlt · Python]
    B --> C[Warehouse\nPostgreSQL · DuckDB]
    C --> D[Transform\ndbt · Tests SQL]
    D --> E[Orchestration & BI\nAirflow · Evidence]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Reproductibilité** | `docker compose up` + 1 commande Makefile | Aucun setup manuel opaque |
| **Modélisation dbt** | Couches `staging` → `intermediate` → `marts` | Standard d'architecture Analytics Engineering |
| **Tests & Docs dbt** | `dbt test` vert + `dbt docs` généré | Unicité, non-nullité, intégrité référentielle, lignage |
| **CI/CD** | Workflow GitHub Actions (lint SQL/Python + tests) | Niveau équipe data pro |

---

## Stack technique

- **Ingestion** : Python 3.11+, [dlt (data load tool)](https://dlthub.com/docs/intro) ou Polars
- **Warehouse** : PostgreSQL (ou DuckDB avec `dbt-duckdb` pour une version ultra-rapide)
- **Transformation** : [dbt Core](https://docs.getdbt.com/) (SQL + tests + documentation)
- **Orchestration** : [Apache Airflow](https://airflow.apache.org/docs/)
- **BI & Restitution** : [Evidence](https://evidence.dev/), Metabase, Streamlit ou Tableau Public
- **Infrastructure & Qualité** : Docker Compose, Makefile, uv, Ruff

---

## Structure recommandée

```text
15-modern-data-stack-local/
├── pyproject.toml        # Dépendances uv + Ruff
├── Makefile              # Commandes up / ingest / dbt-run / test
├── docker-compose.yml    # PostgreSQL + Airflow + BI
├── ingestion/            # Pipelines dlt / Python (NYC TLC, Olist)
├── dbt/
│   ├── models/
│   │   ├── staging/      # Nettoyage, renommage, typage
│   │   └── marts/        # Tables faits & dimensions métier
│   └── tests/            # Tests qualité personnalisés
├── dags/                 # DAGs Airflow séquençant ingestion -> dbt run -> dbt test
└── bi/                   # Projet Evidence / dashboards Metabase
```

---

## Techniques clés

- **Infrastructure as Code** : Docker Compose complet avec variables d'environnement (`.env.example`) et volumes persistants.
- **Modélisation dbt propre** : séparation stricte staging / marts, modèles incrémentaux sur NYC Taxi, documentation et tests automatisés.
- **Orchestration bout en bout** : DAG Airflow qui enchaîne ingestion, `dbt run`, `dbt test` et rafraîchissement des exports BI.

---

## Ressources

- [dbt Documentation](https://docs.getdbt.com/)
- [dlt (data load tool) Documentation](https://dlthub.com/docs/intro)
- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
- [Evidence — BI as Code](https://evidence.dev/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux passer au niveau production avec une revue de code humaine chaque semaine ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-15-hard-mode) · Besoin de boilerplates prêts à shipper ? [ShipData](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-15-shipdata)
