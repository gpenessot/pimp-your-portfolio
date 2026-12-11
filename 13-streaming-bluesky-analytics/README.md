# 13 · Streaming Bluesky analytics

> Pipeline temps réel de détection de tendances et d'analyse de sentiment sur le flux public Bluesky Jetstream.

---

## Problématique

- **Contexte** : Suivre des tendances sociales en direct demande un traitement en flux continu (fenêtres glissantes), pas un script batch lancé une fois par jour.
- **Défi** : Ingérer un flux WebSocket soutenu, corréler des événements atomiques (posts + likes/reposts séparés) et scorer le sentiment avec une latence inférieure à la seconde.
- **Objectif** : Détecter les **sujets tendance et leur polarité en temps réel** sur des mots-clés ou langues ciblés, le tout lançable localement via Docker Compose.

---

## Données

- **Source streaming** : [Bluesky Jetstream (GitHub officiel)](https://github.com/bluesky-social/jetstream) ([Doc Firehose ATProto](https://bsky.network/docs/advanced-guides/firehose/)) — WebSocket JSON public, **sans authentification**
- **Volume** : ~300–500 événements/seconde sur le flux global, filtrable dès la connexion par collection (`app.bsky.feed.post`, `app.bsky.feed.like`, `app.bsky.feed.repost`)
- **Structure réelle des données** :
  - Posts (`app.bsky.feed.post`) : texte, langue (`langs`), hashtags/facets, `did` auteur, timestamp
  - Engagement (`app.bsky.feed.like`, `app.bsky.feed.repost`) : émis comme **événements séparés** (il faut les agréger en streaming sur `subject.uri` pour reconstruire les compteurs — excellent cas d'usage stateful !)
  - *(Note : le protocole Bluesky standard ne contient pas de géolocalisation GPS native.)*

---

## Architecture technique

```mermaid
flowchart TD
    A[Bluesky\nJetstream WS] --> B[Broker\nRedpanda · Kafka]
    B --> C[Stream Processing\nSpark · Python]
    C --> D[Storage\nPostgreSQL · Redis]
    D --> E[Dashboard Live\nGrafana · Streamlit]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Latence end-to-end** | < 1 s par micro-batch | Vrai temps réel observable dans le dashboard |
| **Agrégation stateful** | Fenêtre glissante (5 min / 15 min) | Détecter les pics de mentions et l'engagement par post |
| **Inférence NLP légère** | Modèle rapide sur CPU | Éviter que le scoring NLP ne crée du lag dans le consumer |
| **Lancement local** | `docker compose up` sans saturer la RAM | Reproductible sur un laptop standard |

---

## Stack technique

- **Broker** : **[Redpanda](https://docs.redpanda.com/streaming/current/home/)** (compatible API Kafka, binaire léger sans JVM ni ZooKeeper — idéal en local) ou Apache Kafka
- **Processing** : Apache Spark Structured Streaming (ou consumer Python async / Bytewax pour un profil plus léger)
- **NLP temps réel** : modèle léger (scikit-learn, VADER ou Transformer quantifié ONNX — évite un TensorFlow lourd dans le consumer)
- **Storage** : PostgreSQL (historique agrégé) + Redis (compteurs fenêtres glissantes)
- **Visualisation & Deploy** : Grafana (ou Streamlit auto-refresh), Docker Compose, uv, Ruff

---

## Structure recommandée

```text
13-streaming-bluesky-analytics/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── docker-compose.yml    # Redpanda/Kafka + PostgreSQL + Redis + Grafana
├── producer/             # Ingestion WebSocket Jetstream -> topics posts & likes
├── consumer/             # Agrégation fenêtres glissantes + scoring sentiment
├── ml/                   # Chargement modèle NLP léger + benchmark latence
├── storage/              # Schémas PostgreSQL
├── dashboard/            # Provisioning dashboard Grafana
└── tests/                # Tests parsing payloads Jetstream & fenêtres
```

---

## Techniques clés

- **Découplage ingestion / traitement** : deux topics distincts (`bsky.posts`, `bsky.engagement`) pour absorber les pics sans perte de messages.
- **Agrégation temps réel** : jointure/comptage des événements `like` et `repost` par `post_uri` dans Redis ou Spark Structured Streaming.
- **Observabilité streaming** : suivi du consumer lag, débit messages/sec et latence d'inférence NLP.

---

## Ressources

- [Bluesky Jetstream (GitHub officiel)](https://github.com/bluesky-social/jetstream)
- [ATProto Firehose Documentation](https://bsky.network/docs/advanced-guides/firehose/)
- [Redpanda Documentation (compatible Kafka)](https://docs.redpanda.com/streaming/current/home/)
- [Apache Kafka Quickstart](https://kafka.apache.org/quickstart)
- [Spark Structured Streaming Guide](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine sur ton architecture ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-13-hard-mode) · Besoin de boilerplates propres (`uv`, `Ruff`, Docker) ? [ShipData](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-13-shipdata)
