# 06 · Dashboard KPIs e-commerce

> Dashboard BI professionnel sur modèle en étoile pour piloter une startup e-commerce quand Excel ne suffit plus.

---

## Problématique

- **Contexte** : La startup e-commerce n'a **aucune visibilité consolidée** sur ses performances.
- **Problème** : Les exports Excel manuels craquent au-delà de 500k transactions annuelles et génèrent des chiffres contradictoires.
- **Objectif** : Mettre en place un modèle analytique propre et un **dashboard partageable** avec KPIs e-commerce fiables pour le CEO et l'équipe marketing.

---

## Données

- **Source** : [Online Retail Dataset - UCI](https://archive.ics.uci.edu/dataset/352/online+retail)
- **Volume** : 541 909 transactions (1 an de ventes UK & international)
- **Enrichissement** : [Faker](https://faker.readthedocs.io/) pour simuler un flux incrémental de commandes récentes
- **Pièges réels du dataset à nettoyer** : factures annulées (`InvoiceNo` commençant par `C`), quantités négatives, `CustomerID` manquants, prix unitaires nuls

---

## Architecture technique

```mermaid
flowchart TD
    A[UCI Excel · CSV] --> B[ETL Python\nPolars · pandas]
    B --> C[Star Schema\nPostgreSQL · DuckDB]
    C --> D[BI / App\nPower BI · Tableau · Evidence]
    D --> E[Publication\nLien public recruteur]
```

---

## KPIs implémentés

- **Ventes** : chiffre d'affaires (jour, mois, YTD), évolution N vs N-1, taux d'annulation, top 10 produits et pays
- **Clients** : nouveaux vs récurrents, panier moyen (AOV), fréquence d'achat, segmentation **RFM** (*Recency, Frequency, Monetary*)
- **Cohortes** : rétention par mois de première commande et LTV cumulée par cohorte

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Temps de chargement** | < 3 secondes | Modèle en étoile propre, pas de table plate mal indexée |
| **Qualité des données** | 100 % annulations/anomalies documentées | Règles métier explicites (CA brut vs CA net) |
| **Refresh automatisé** | Pipeline ETL reproductible | Exécutable en 1 commande (`uv run ...`) |
| **Démo accessible** | URL publique ou démo vidéo/GIF claire | Un recruteur doit voir le résultat en 10 secondes |

> **Astuce déploiement portfolio** : **Power BI Service (version gratuite)** ne permet pas de partager un lien public avec un compte personnel (`@gmail.com`) et impose une licence Pro pour le partage privé. Pour un portfolio testable par un recruteur en 1 clic, publie plutôt sur **Tableau Public** (gratuit), **Streamlit Community Cloud** ou **[Evidence](https://evidence.dev/)** (BI as code), et joins le fichier `.pbix` + captures/GIF si tu cibles Power BI.

---

## Stack technique

- **ETL** : Python 3.11+, Polars ou pandas, SQLAlchemy
- **Base analytique** : PostgreSQL ou DuckDB (modèle en étoile : `fact_sales`, `dim_customer`, `dim_product`, `dim_date`)
- **BI & Partage** : Power BI Desktop (DAX) + version partageable sur Tableau Public, Streamlit ou [Evidence](https://evidence.dev/)
- **Qualité & Dev** : uv, Ruff, SQL

---

## Structure recommandée

```text
06-dashboard-kpis-ecommerce/
├── pyproject.toml        # Dépendances uv
├── src/
│   ├── etl_pipeline.py   # Nettoyage anomalies + chargement
│   └── simulator.py      # Enrichissement Faker (optionnel)
├── sql/
│   ├── schema.sql        # Modèle en étoile
│   └── kpis.sql          # Requêtes RFM et cohortes
├── dashboards/
│   ├── ecommerce.pbix    # Power BI Desktop (ou projet Evidence / Streamlit)
│   └── screenshots/      # Captures HD pour le README
└── data/                 # Fichier UCI brut (non versionné)
```

---

## Ressources

- [Online Retail Dataset - UCI](https://archive.ics.uci.edu/dataset/352/online+retail)
- [Power BI Documentation - Microsoft Learn](https://learn.microsoft.com/power-bi/)
- [DAX Patterns](https://www.daxpatterns.com/)
- [Evidence — BI as Code](https://evidence.dev/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux que ton portfolio déclenche des entretiens ? Découvre [Portfolio Impactant](https://www.mes-formations-data.fr/formation/portfolio-impactant?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-06-portfolio) · Tu préfères un accompagnement 1:1 sous contrainte ? [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-06-hard-mode)
