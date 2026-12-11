# 08 · Attribution marketing multi-touch

> Construire un modèle d'attribution multi-touch (heuristiques + chaînes de Markov / Shapley) pour réallouer efficacement un budget marketing.

---

## Problématique

- **Contexte** : L'entreprise investit sur plusieurs canaux (paid search, display, social, email) mais pilote encore ses budgets au *last click*, sous-estimant les canaux de découverte.
- **Défi** : Reconstruire les parcours utilisateurs complets et mesurer la contribution marginale de chaque point de contact à la conversion.
- **Objectif** : Comparer les modèles d'attribution classiques et data-driven pour recommander une réallocation budgétaire visant **+15 à +20 % de ROAS**.

---

## Données

- **Source principale** : [Criteo Attribution Modeling for Bidding Dataset](https://ailab.criteo.com/criteo-attribution-modeling-bidding-dataset/)
- **Volume** : 30 jours de trafic display réel (~16 millions d'impressions, clics, campagnes, coûts, conversions — échantillonnable proprement avec DuckDB)
- **Features clés** : `timestamp`, `uid`, `campaign`, `click`, `conversion`, `cost`, `time_since_last_click`, variables contextuelles
- **Alternative e-commerce** : dataset public Google Analytics 4 sur BigQuery (`bigquery-public-data.ga4_obfuscated_sample_ecommerce`)

---

## Architecture technique

```mermaid
flowchart TD
    A[Criteo Dataset\nParquet] --> B[Parcours Users\nDuckDB · Polars]
    B --> C[Attribution\nHeuristiques · Markov]
    C --> D[Budget Optim.\nscipy.optimize]
    D --> E[Dashboard\nEvidence · Power BI]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Modèles comparés** | 5 heuristiques + 1 data-driven | First/Last click, Linear, Time Decay, U-shaped + Chaînes de Markov (ou Shapley) |
| **Analyse ROAS / CPA** | Comparaison avant / après | Quantifier les écarts d'attribution par campagne/canal |
| **Optimisation budget** | Simulation contrainte (`scipy`) | Recommandations concrètes avec plafonds min/max par canal |
| **Restitution métier** | Dashboard clair pour équipe Marketing | Compréhensible sans jargon mathématique |

---

## Stack technique

- **Data & Parcours** : Python 3.11+, [DuckDB](https://duckdb.org/), Polars (ou pandas)
- **Modélisation** : implémentation Python des modèles d'attribution (heuristiques + matrice de transition Markov / *removal effect*)
- **Optimisation** : `scipy.optimize`
- **BI & Restitution** : [Evidence](https://evidence.dev/), Streamlit, Tableau Public ou Power BI
- **Qualité & Dev** : uv, Ruff, pytest

---

## Structure recommandée

```text
08-marketing-attribution/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── notebooks/            # EDA des parcours (longueur, délais de conversion)
├── src/
│   ├── journeys.py       # Construction des séquences par utilisateur (DuckDB)
│   ├── heuristics.py     # First, Last, Linear, Time Decay, U-shaped
│   ├── markov.py         # Chaînes de Markov + removal effect
│   └── budget_opt.py     # Réallocation budgétaire (scipy)
├── dashboard/            # App Streamlit ou rapport Evidence
├── tests/                # Vérification somme des crédits == conversions
└── data/                 # Échantillon Criteo Parquet (non versionné)
```

---

## Modèles d'attribution à implémenter

1. **First click** (100 % au premier touchpoint)
2. **Last click** (100 % au dernier touchpoint — baseline)
3. **Linear** (répartition égale sur le parcours)
4. **Time decay** (poids croissant à l'approche de la conversion)
5. **U-shaped / Position-based** (40 % premier, 40 % dernier, 20 % intermédiaires)
6. **Chaînes de Markov** (*removal effect* : impact réel sur le taux de conversion si on supprime un canal)

---

## Ressources

- [Criteo AI Lab — Attribution Modeling Dataset](https://ailab.criteo.com/criteo-attribution-modeling-bidding-dataset/)
- [DuckDB Documentation](https://duckdb.org/)
- [Evidence — BI as Code](https://evidence.dev/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux que ton portfolio déclenche des entretiens ? Découvre [Portfolio Impactant](https://www.mes-formations-data.fr/formation/portfolio-impactant?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-08-portfolio) · Tu préfères un accompagnement 1:1 sous contrainte ? [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-08-hard-mode)
