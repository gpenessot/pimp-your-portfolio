# 04 · Analyse de sentiment des avis produits

> Extraire automatiquement les points forts, irritants et thèmes clés de centaines de milliers d'avis clients.

---

## Problématique

- **Contexte** : L'entreprise reçoit des milliers d'avis clients chaque semaine et ne peut pas les lire manuellement.
- **Défi** : Identifier rapidement la polarité (positif / neutre / négatif) **et** les sujets récurrents par produit (livraison, packaging, goût, SAV).
- **Objectif** : Automatiser l'analyse de sentiment et l'extraction de topics pour orienter les équipes Produit et Qualité.

---

## Données

- **Source historique** : [Amazon Fine Food Reviews - Kaggle](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews) (568 454 avis avec notes 1–5)
- **Flux temps réel (ouvert, sans approbation complexe)** : [Hacker News API](https://github.com/HackerNews/API) (100 % publique, sans clé) ou [Bluesky Jetstream](https://github.com/bluesky-social/jetstream) (WebSocket public) pour analyser des retours produits en direct
  *(Note : l'API Reddit n'offre plus d'accès self-service simple depuis fin 2025 ; privilégie une API réellement ouverte.)*
- **Langue** : principalement anglais (multilingue possible via modèles Transformers)

---

## Architecture technique

```mermaid
flowchart TD
    A[Amazon CSV\nHN / Bluesky API] --> B[Nettoyage\nPolars · pandas]
    B --> C[NLP Pipeline\nTF-IDF · Transformers]
    C --> D[Topics & Insights\nClustering · Scores]
    D --> E[Dashboard\nStreamlit · Plotly]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Macro F1 / Accuracy** | > 85 % | Mesure fiable malgré le déséquilibre des notes (majorité de 5★) |
| **Extraction de topics** | Top 5 thèmes par produit | Passer d'un simple score à des insights actionnables |
| **Baseline vs Transformer** | Benchmark documenté | Justifier le compromis qualité / latence / coût CPU |
| **Dashboard déployé** | Filtrable par produit et période | Démo testable en 1 clic par un recruteur |

---

## Stack technique

- **Collecte** : `httpx` (API publique Hacker News ou Bluesky)
- **NLP** : scikit-learn (baseline TF-IDF + LogisticRegression), Hugging Face `transformers` (modèle pré-entraîné léger type DistilBERT / RoBERTa), topic modeling
- **Data** : Polars ou pandas, DuckDB
- **Visualisation & Deploy** : Streamlit, Plotly, Docker
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
04-sentiment-analysis-reviews/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── notebooks/            # EDA, erreur d'analyse sur avis ambigus (3★)
├── src/
│   ├── collector.py      # Collecte flux API temps réel
│   ├── baseline.py       # Pipeline TF-IDF + scikit-learn
│   ├── sentiment.py      # Inférence batch Transformers + cache
│   └── topics.py         # Extraction des irritants par produit
├── app/                  # Dashboard Streamlit (recherche produit + tendances)
├── tests/                # Tests unitaires nettoyage & prédiction
└── data/                 # Avis bruts (non versionnés)
```

---

## Livrables clés

1. **Baseline rapide** TF-IDF + régression logistique pour disposer d'un repère chiffré en quelques secondes.
2. **Modèle Transformers pré-entraîné** avec comparaison honnête (F1, temps d'inférence, gestion des avis 3★ neutres).
3. **Extraction automatique des aspects/topics** positifs et négatifs par produit.
4. **Collecteur temps réel** branché sur une API publique sans friction.
5. **Dashboard Streamlit déployé** avec suivi quotidien du sentiment et alertes sur baisse brutale.

---

## Ressources

- [Amazon Fine Food Reviews - Kaggle](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews)
- [Hacker News API (publique, sans clé)](https://github.com/HackerNews/API)
- [Bluesky Jetstream (flux public temps réel)](https://github.com/bluesky-social/jetstream)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-04-hard-mode) · Besoin de déployer une app Streamlit propre ? [Streamlit Unleashed](https://www.mes-formations-data.fr/formation/streamlit-unleashed?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-04-streamlit)
