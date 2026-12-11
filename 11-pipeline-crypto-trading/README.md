# 11 · Pipeline crypto trading

> Pipeline robuste multi-sources pour collecter l'historique et le flux live de 50+ cryptomonnaies et les servir via API.

---

## Problématique

- **Contexte** : Analyser les cryptomonnaies nécessite de combiner des données de marché haute fréquence (OHLCV) et des métadonnées de référence (market cap, capitalisation, catégories).
- **Défi** : Concevoir une architecture qui sépare proprement le **batch orchestré** (historique + enrichissement) du **streaming/live** (sans tomber dans l'anti-pattern d'un DAG Airflow déclenché toutes les minutes).
- **Objectif** : Collecter et servir de façon fiable les données de **50+ cryptos** avec historique Parquet, stockage PostgreSQL et API de consultation rapide.

---

## Données

- **Marché OHLCV & live WebSocket (source principale, sans clé API)** : [Binance Spot API Docs](https://github.com/binance/binance-spot-api-docs) (`api.binance.com/api/v3/klines` + WebSocket public)
- **Métadonnées & market cap (batch horaire)** : [CoinGecko API](https://www.coingecko.com/en/api) ([Documentation](https://docs.coingecko.com/)) — clé gratuite Demo limitée à **10 000 crédits/mois**, donc à appeler en batch (ex. toutes les heures), pas à la minute
- **Volume** : 50+ paires USDT, historique klines + flux live
- **Features** : OHLCV (open, high, low, close, volume), spread, market cap, volatilité réalisée

---

## Architecture technique

```mermaid
flowchart TD
    A[Binance WS/REST\nCoinGecko Batch] --> B[Ingestion\nPython · Airflow]
    B --> C[Storage\nPostgreSQL · Parquet]
    C --> D[Agrégations\nPolars · DuckDB]
    D --> E[Serving\nFastAPI · Docker]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Idempotence** | Relance sans doublons (`UPSERT` / partitionnement date) | Indispensable en Data Engineering |
| **Résilience API** | Retry exponentiel + gestion rate limits (`429`) | Les APIs crypto coupent ou limitent fréquemment |
| **Séparation Batch / Live** | Airflow horaire/quotidien + collector WebSocket dédié | Évite l'anti-pattern Airflow sub-minute |
| **Latence API serving** | < 200 ms | Requête fluide pour backtesting et dashboard |

---

## Stack technique

- **Orchestration (batch)** : Apache Airflow (historique, backfill, métadonnées CoinGecko)
- **Collecte live** : Python async (`httpx` / `websockets`) sur les flux publics Binance
- **Storage** : PostgreSQL (données récentes / serving) + Parquet partitionné par date/symbole (historique)
- **Processing** : Polars ou DuckDB (ou PySpark si tu veux démontrer Spark)
- **Serving & Deploy** : FastAPI, Docker Compose, uv, Ruff, pytest

---

## Structure recommandée

```text
11-pipeline-crypto-trading/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── docker-compose.yml    # PostgreSQL + Airflow + Collector + API
├── dags/                 # DAGs Airflow (backfill klines + batch CoinGecko)
├── src/
│   ├── binance_ws.py     # Collector WebSocket temps réel
│   ├── coingecko.py      # Client batch avec retry & gestion quota
│   └── transforms.py     # Calcul indicateurs (VWAP, volatilité, rendements)
├── api/                  # FastAPI (/prices, /ohlcv, /health)
├── storage/              # Schémas PostgreSQL & partitionnement Parquet
├── tests/                # Tests idempotence et parsing API (mocks)
└── data/                 # Fichiers Parquet locaux (non versionnés)
```

---

## Techniques clés

- **Orchestration propre** : DAGs Airflow idempotents avec `catchup` maîtrisé, retry exponentiel et alertes d'échec.
- **Stockage hybride** : PostgreSQL indexé sur `(symbol, timestamp)` pour l'API + Parquet partitionné pour les backtests analytiques.
- **Observabilité** : logs structurés, compteurs de fraîcheur des données et vérification automatique des trous temporels.

---

## Ressources

- [Binance Spot API Docs (GitHub officiel)](https://github.com/binance/binance-spot-api-docs)
- [CoinGecko API Documentation](https://docs.coingecko.com/)
- [Apache Airflow Documentation](https://airflow.apache.org/docs/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine sur ton architecture ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-11-hard-mode) · Besoin de boilerplates propres (`uv`, `Ruff`, ETL) ? [ShipData](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-11-shipdata)
