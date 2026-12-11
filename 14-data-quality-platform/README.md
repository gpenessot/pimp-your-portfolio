# 14 · Data quality platform

> Plateforme de monitoring automatisé (profiling, contrats de données, drift ML) pour détecter les anomalies avant la production.

---

## Problématique

- **Contexte** : Les équipes data passent jusqu'à **40 % de leur temps** à débugger en urgence des pipelines cassés ou des KPIs faux découverts par le métier.
- **Défi** : Détecter proactivement les ruptures de schéma, valeurs aberrantes, retards de fraîcheur et dérives de distribution (data/ML drift) avant qu'ils n'atteignent les dashboards ou modèles.
- **Objectif** : Mettre en place un **socle de qualité de données réutilisable** avec exécution automatisée, dashboard de santé et alertes.

---

## Données

- **Sources** : les datasets de tes autres projets portfolio (ex. projets 01, 06 ou 12)
- **Simulation de chaos** : générateur Python injectant des anomalies contrôlées (colonnes renommées, pic de valeurs nulles, doublons, dérive de moyenne/catégories, fraîcheur expirée)
- **Types de contrôles** : schéma, complétude, unicité, fraîcheur, règles métier, data drift ML

---

## Architecture technique

```mermaid
flowchart TD
    A[Sources + Chaos\nGenerator] --> B[Profiling\nfg-data-profiling]
    B --> C[Contrôles\nGreat Expectations · Soda]
    C --> D[ML Drift\nEvidently AI]
    D --> E[Dashboard & Alertes\nMetabase · Slack]
```

---

## Critères de réussite

| Métrique | Objectif | Justification |
|---|---|---|
| **Taux de détection chaos** | > 95 % des anomalies injectées | Prouver par tests que les garde-fous attrapent vraiment les pannes |
| **CI/CD Quality Gate** | Pipeline bloqué en cas d'échec critique | Passer de la détection passive à la prévention active |
| **Drift ML** | Rapport train vs production automatisé | Alerter avant que les performances d'un modèle ne chutent |
| **Lisibilité** | Tableau de bord centralisé des scores qualité | Suivi dans le temps compréhensible par les équipes |

---

## Stack technique

- **Profiling** : **[fg-data-profiling](https://github.com/Data-Centric-AI-Community/fg-data-profiling)** *(nouveau nom de `ydata-profiling`)*
- **Tests déclaratifs** : [Great Expectations](https://docs.greatexpectations.io/) ou Soda Core (ou Pandera côté Python)
- **Drift ML** : [Evidently AI](https://docs.evidentlyai.com/)
- **Orchestration** : Prefect (ou GitHub Actions)
- **Monitoring & Alerting** : Metabase (ou Streamlit) + webhook Slack / Discord / email
- **Qualité & Dev** : uv, Ruff, pytest, Docker Compose

---

## Structure recommandée

```text
14-data-quality-platform/
├── pyproject.toml        # Dépendances uv + Ruff/pytest
├── chaos/                # Générateur d'anomalies contrôlées (tests de résilience)
├── profiling/            # Auto-profiling sur nouvelles livraisons
├── expectations/         # Suites Great Expectations / contrats de données
├── drift/                # Rapports de dérive train vs serving (Evidently)
├── orchestration/        # Flows Prefect + dispatch d'alertes
├── dashboard/            # Config Metabase / app suivi scores qualité
└── tests/                # Tests vérifiant que chaque anomalie déclenche une alerte
```

---

## Techniques clés

- **Chaos testing data** : un portfolio qui *injecte* des pannes réalistes et démontre que sa plateforme les détecte automatiquement marque énormément de points en entretien Data Engineer.
- **Contrats de données déclaratifs** : règles versionnées dans Git (schéma, plages de valeurs, non-nullité, unicité, fraîcheur).
- **Drift detection** : comparaison statistique régulière des distributions d'entrée et de sortie d'un modèle ML avec Evidently.

---

## Ressources

- [fg-data-profiling (ex-ydata-profiling)](https://github.com/Data-Centric-AI-Community/fg-data-profiling)
- [Great Expectations Documentation](https://docs.greatexpectations.io/)
- [Evidently AI Documentation](https://docs.evidentlyai.com/)

---

## Auteur

> ✏️ À remplacer par tes infos dans ta copie du projet. N'ouvre pas de pull request avec ces changements sur le dépôt d'origine.

**Votre Nom**
- GitHub : [@votre-username](https://github.com/votre-username)
- LinkedIn : [Votre Profil](https://linkedin.com/in/votre-profil)
- Portfolio : [votre-site.com](https://votre-site.com)

---

[← Retour aux 15 projets](../README.md) · Tu veux une revue de code humaine chaque semaine ? Découvre [Hard Mode](https://www.mes-formations-data.fr/hard-mode?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-14-hard-mode) · Besoin de boilerplates propres (`uv`, `Ruff`, CI) ? [ShipData](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=project-14-shipdata)
