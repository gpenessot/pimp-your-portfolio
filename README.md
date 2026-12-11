![Pimp Your Portfolio : le point de départ pour professionnaliser vos projets data et passer au niveau production-ready](assets/github-banner.png)

# 15 projets data pour un *portfolio professionnel*

Ton GitHub ne te vend pas, ce repo t'aide à changer ça :)

<p align="center">
  <a href="https://www.mes-formations-data.fr/hard-mode?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=pimp-your-portfolio&amp;utm_content=hard-mode-pill"><img src="assets/pill-hard-mode.svg" alt="Hard Mode 1:1" height="30" /></a>
  <a href="https://pim.ms/t8Oupvs"><img src="assets/pill-datagyver.svg" alt="Newsletter DataGyver · 1 500+ abonnés" height="30" /></a>
  <a href="https://www.mes-formations-data.fr/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=pimp-your-portfolio&amp;utm_content=site-pill"><img src="assets/pill-site.svg" alt="mes-formations-data.fr" height="30" /></a>
</p>

---

<details>
<summary><b>Table des matières</b></summary>

- [Le problème](#le-probleme)
- [Ce que contient ce repo](#ce-que-contient)
- [Comment l'utiliser](#comment-lutiliser)
- [Qui suis-je ?](#qui-suis-je)
- [Data Scientist](#data-scientist)
  - [01 · Churn client télécom](#01--churn-client-télécom)
  - [02 · Fraude bancaire temps réel](#02--fraude-bancaire-temps-réel)
  - [03 · Optimisation prix e-commerce](#03--optimisation-prix-e-commerce)
  - [04 · Sentiment des avis produits](#04--sentiment-des-avis-produits)
  - [05 · Prévision énergétique](#05--prévision-énergétique)
- [Data Analyst](#data-analyst)
  - [06 · Dashboard KPIs e-commerce](#06--dashboard-kpis-e-commerce)
  - [07 · Cohortes app mobile](#07--cohortes-app-mobile)
  - [08 · Attribution multi-touch](#08--attribution-multi-touch)
  - [09 · People analytics : turnover](#09--people-analytics--turnover)
  - [10 · Supply chain analytics](#10--supply-chain-analytics)
- [Data Engineer](#data-engineer)
  - [11 · Pipeline crypto trading](#11--pipeline-crypto-trading)
  - [12 · ETL open data gouv](#12--etl-open-data-gouv)
  - [13 · Streaming Bluesky](#13--streaming-bluesky)
  - [14 · Data quality platform](#14--data-quality-platform)
  - [15 · Modern data stack local](#15--modern-data-stack-local)
- [Conseils pour réussir](#conseils)
- [Tu veux aller plus loin ?](#aller-plus-loin)
- [Ressources complémentaires](#ressources)

</details>

<p align="center"><a id="le-probleme"></a><img src="assets/heading-le-probleme.svg" alt="Le problème" width="100%" /></p>

La plupart des GitHub de data analysts et data scientists tiennent en :
- des repos "test" ou "titanic_kaggle"
- du code généré par IA que personne ne sait défendre en entretien
- zéro README lisible
- rien de déployé
- aucune cohérence entre projets

Résultat : les recruteurs passent, les opportunités aussi.

<p align="center"><a id="ce-que-contient"></a><img src="assets/heading-ce-que-contient.svg" alt="Ce que contient ce repo" width="100%" /></p>

**15 projets data avec de vraies problématiques business**, pas du Titanic.

Chaque projet inclut :
- Une problématique métier réelle chiffrée
- Un dataset public ou une API gratuite à jour
- Une architecture technique complète
- Des livrables professionnels attendus
- Des critères de réussite concrets (et un starter Python `uv` + `ruff` + `pytest` sur le projet 01)

<p align="center"><img src="assets/group-ds.svg" alt="Data Scientist · 5 projets" height="28" /></p>

<p align="center">
  <a href="#01--churn-client-télécom"><img src="assets/card-01.svg" alt="01 · Churn client télécom : Repérer les clients à risque 3 mois avant leur départ" width="410" /></a>
  <a href="#02--fraude-bancaire-temps-réel"><img src="assets/card-02.svg" alt="02 · Fraude bancaire temps réel : Détecter 95 % des fraudes en moins de 50 ms" width="410" /></a>
  <br/>
  <a href="#03--optimisation-prix-e-commerce"><img src="assets/card-03.svg" alt="03 · Optimisation prix e-commerce : +15 % de CA en ajustant les prix à l&#x27;élasticité" width="410" /></a>
  <a href="#04--sentiment-des-avis-produits"><img src="assets/card-04.svg" alt="04 · Sentiment des avis produits : Extraire points forts et faibles de milliers d&#x27;avis" width="410" /></a>
  <br/>
  <a href="#05--prévision-énergétique"><img src="assets/card-05.svg" alt="05 · Prévision énergétique : Prédire la demande électrique à H+1 et H+24" width="410" /></a>
</p>

<p align="center"><img src="assets/group-da.svg" alt="Data Analyst · 5 projets" height="28" /></p>

<p align="center">
  <a href="#06--dashboard-kpis-e-commerce"><img src="assets/card-06.svg" alt="06 · Dashboard KPIs e-commerce : Un vrai dashboard de KPIs quand Excel ne suffit plus" width="410" /></a>
  <a href="#07--cohortes-app-mobile"><img src="assets/card-07.svg" alt="07 · Cohortes app mobile : Comprendre pourquoi 60 % des users partent après J+1" width="410" /></a>
  <br/>
  <a href="#08--attribution-multi-touch"><img src="assets/card-08.svg" alt="08 · Attribution multi-touch : Savoir quel canal convertit pour piloter le budget" width="410" /></a>
  <a href="#09--people-analytics--turnover"><img src="assets/card-09.svg" alt="09 · People analytics : turnover : Prédire et prévenir les départs (25 % de turnover)" width="410" /></a>
  <br/>
  <a href="#10--supply-chain-analytics"><img src="assets/card-10.svg" alt="10 · Supply chain analytics : Réduire ruptures (15 %) et surstocks (30 %)" width="410" /></a>
</p>

<p align="center"><img src="assets/group-de.svg" alt="Data Engineer · 5 projets" height="28" /></p>

<p align="center">
  <a href="#11--pipeline-crypto-trading"><img src="assets/card-11.svg" alt="11 · Pipeline crypto trading : Pipeline historique et live pour 50+ cryptos" width="410" /></a>
  <a href="#12--etl-open-data-gouv"><img src="assets/card-12.svg" alt="12 · ETL open data gouv : Unifier les données publiques dans un warehouse" width="410" /></a>
  <br/>
  <a href="#13--streaming-bluesky"><img src="assets/card-13.svg" alt="13 · Streaming Bluesky : Sentiment en temps réel sur les sujets tendance" width="410" /></a>
  <a href="#14--data-quality-platform"><img src="assets/card-14.svg" alt="14 · Data quality platform : Monitorer la qualité data au lieu de debugger" width="410" /></a>
  <br/>
  <a href="#15--modern-data-stack-local"><img src="assets/card-15.svg" alt="15 · Modern data stack local : Une stack data complète qui tourne sur un laptop" width="410" /></a>
</p>

<p align="center"><a id="comment-lutiliser"></a><img src="assets/heading-comment-lutiliser.svg" alt="Comment l&#x27;utiliser" width="100%" /></p>

1. **Choisis UN projet** qui te motive.
2. **Crée un dépôt neuf à ton nom** et copies-y le dossier du projet (bouton `Code` → `Download ZIP`, puis copie du dossier). Le projet 01 inclut un starter Python prêt à tourner (`uv`, `ruff`, `pytest`) ; les projets 02 à 15 te donnent le cahier des charges complet.
   Pas de fork : un fork affiche « forked from gpenessot/pimp-your-portfolio » et ses commits ne comptent pas dans ton graphe de contributions.
3. **Remplace la section `## Auteur`** (nom, liens GitHub, LinkedIn, portfolio) par tes infos, dans ta copie.
4. **Commence par un MVP simple**, itère, puis partage tes progrès.

> Ta version d'un projet vit dans ton dépôt, pas ici : n'ouvre pas de pull request avec tes infos perso sur ce repo. Les PR sont bienvenues pour corriger un lien ou ajouter un dataset ou une API.

> **Tu préfères avancer sous contrainte avec une revue de code humaine chaque semaine ?** Découvre [Hard Mode (10 semaines, 1:1)](#aller-plus-loin) — ou les [formations autonomes](#aller-plus-loin) (*ShipData*, *Portfolio Impactant*, *Streamlit Unleashed*) en bas de page.

<p align="center"><a id="qui-suis-je"></a><img src="assets/heading-qui-suis-je.svg" alt="Qui suis-je ?" width="100%" /></p>

**Gaël Penessot**, TOP 10 Data Science France (Favikon)

- Auteur de *Business Intelligence avec Python* (ENI Éditions, 600+ ventes, 2e édition décembre 2026)
- Formateur Python data (DataScientest, OpenClassrooms, LinkedIn Learning), jury chez Simplon
- 30k+ abonnés LinkedIn
- Newsletter [DataGyver](https://pim.ms/t8Oupvs) : tips data chaque mois

<p align="center"><a id="data-scientist"></a><img src="assets/heading-data-scientist.svg" alt="Data Scientist : projets 1 à 5" width="100%" /></p>

### 01 · Churn client télécom

→ [Ouvrir le starter complet (code, tests, pyproject.toml)](./01-churn-prediction-telecom/)

`PROBLÈME`

L'entreprise de télécommunications perd 25 % de ses clients chaque année. Le coût d'acquisition d'un nouveau client (CAC) est 5× plus élevé que la rétention. Objectif : identifier les clients à risque 3 mois avant leur départ.

`DONNÉES`

- **Source** : [Telco Customer Churn - IBM](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- **Volume** : 7 043 clients avec 21 features
- **Features clés** : Démographie, services souscrits, historique paiements, support client
- **Enrichissement** : Simuler des events temps réel avec [Faker](https://faker.readthedocs.io/)

`ARCHITECTURE`

<p align="center"><img src="assets/arch-01.svg" alt="Architecture 01 : Kaggle CSV → Feature Engineering → ML Pipeline (XGBoost, MLflow) → API FastAPI Docker → Dashboard Streamlit Plotly" width="100%" /></p>

`LIVRABLES`

1. **Notebook Jupyter** avec analyse exploratoire (pandas, matplotlib, seaborn)
2. **Pipeline ML** sans data leakage (`ColumnTransformer` + XGBoost + validation croisée)
3. **API REST** FastAPI containerisée avec Docker
4. **Dashboard Streamlit** avec explicabilité SHAP pour visualiser les prédictions
5. **MLflow** pour tracker les expériences et modèles + tests `pytest` & `ruff`

`RÉUSSITE`

- Recall > 80 % sur la classe churn (minimiser les faux négatifs) et Precision > 70 %
- API avec latence < 100 ms
- Déploiement Docker et CI verte fonctionnels

`STACK`

- **ML** : Python 3.11+, pandas, numpy, scikit-learn, XGBoost, SHAP
- **MLOps** : MLflow, Docker, GitHub Actions
- **API** : FastAPI, Pydantic
- **Viz** : Streamlit, Plotly
- **Dev** : uv, Ruff, pytest, Jupyter

---

### 02 · Fraude bancaire temps réel

→ [Ouvrir la fiche projet](./02-fraud-detection-banking/)

`PROBLÈME`

La banque subit 2M€ de pertes annuelles dues à la fraude. Les transactions frauduleuses représentent 0,17 % du volume mais 15 % des pertes. Objectif : détecter 95 % des fraudes en < 50 ms.

`DONNÉES`

- **Source** : [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- **Volume** : 284 807 transactions sur 2 jours
- **Simulation** : Flux Python avec [Faker](https://faker.readthedocs.io/) pour ajouter des identifiants clients/cartes (absents du CSV anonymisé)
- **Features** : 28 variables (PCA transformées) + montant + temps

`ARCHITECTURE`

<p align="center"><img src="assets/arch-02.svg" alt="Architecture 02 : CSV + Faker → Feature Engineering → XGBoost PR-AUC → Scoring API FastAPI Redis → Monitoring Prometheus Grafana" width="100%" /></p>

`LIVRABLES`

1. **Simulateur de transactions** avec Faker pour flux temps réel
2. **Pipeline ML** XGBoost avec gestion du déséquilibre sans leakage (split temporel/stratifié + PR-AUC)
3. **API REST** FastAPI + cache Redis pour prédictions temps réel
4. **Monitoring** Prometheus + Grafana (ou dashboard Plotly/Streamlit en MVP)
5. **Tests de charge** validant la latence p95 < 50 ms

`RÉUSSITE`

- Recall > 95 % et Precision > 90 % (PR-AUC > 0.85)
- Latence < 50 ms par prédiction via API
- Containerisation Docker complète

`STACK`

- **ML** : Python 3.11+, pandas, scikit-learn, XGBoost, imbalanced-learn
- **API & Cache** : FastAPI, uvicorn, Redis
- **Monitoring** : Prometheus, Grafana (ou Plotly)
- **Deploy & Dev** : Docker, uv, Ruff, pytest

---

### 03 · Optimisation prix e-commerce

→ [Ouvrir la fiche projet](./03-price-optimization-ecommerce/)

`PROBLÈME`

La marketplace e-commerce veut maximiser son chiffre d'affaires en ajustant les prix selon la demande et l'élasticité. Objectif : +15 % de CA sans perdre de volume.

`DONNÉES`

- **Source** : [Brazilian E-Commerce Public Dataset (Olist)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Volume** : 100k commandes, 32k produits, 9 tables relationnelles
- **Enrichissement** : [Frankfurter API](https://frankfurter.dev/) (gratuit, HTTPS, sans clé API, taux historiques & live BCE) pour conversion BRL → EUR/USD
- **Features** : Prix, frais de port, catégorie, avis, saisonnalité, géolocalisation

`ARCHITECTURE`

<p align="center"><img src="assets/arch-03.svg" alt="Architecture 03 : Olist CSV + Frankfurter API → Modélisation DuckDB Polars → Élasticité sklearn XGBoost → Optimisation scipy → Simulateur PM Streamlit" width="100%" /></p>

`LIVRABLES`

1. **Modèle relationnel** DuckDB / Polars avec conversion historique des devises
2. **Modèle de demande & élasticité** par catégorie produit (log-log + XGBoost)
3. **Optimisation des prix** sous contraintes de marge avec `scipy.optimize`
4. **Simulateur interactif** Streamlit (ou Power BI / Tableau Public)
5. **Protocole de tests A/B simulés** pour valider la stratégie

`RÉUSSITE`

- Identification de l'élasticité sur le top 10 catégories
- Simulation montrant +10 % CA potentiel à volume maîtrisé
- Simulateur directement utilisable par les Product Managers

`STACK`

- **Data** : DuckDB, Polars (ou pandas), PostgreSQL
- **ML & Optimization** : scikit-learn, XGBoost, scipy
- **Viz** : Streamlit, Plotly (ou Power BI / Tableau Public)
- **Dev** : uv, Ruff, pytest, Jupyter

---

### 04 · Sentiment des avis produits

→ [Ouvrir la fiche projet](./04-sentiment-analysis-reviews/)

`PROBLÈME`

L'entreprise reçoit des milliers d'avis clients mais n'a pas le temps de les analyser. Objectif : extraire automatiquement la polarité et les irritants majeurs par produit.

`DONNÉES`

- **Source principale** : [Amazon Fine Food Reviews](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews)
- **Flux temps réel ouvert** : [Hacker News API](https://github.com/HackerNews/API) (publique, sans clé) ou [Bluesky Jetstream](https://github.com/bluesky-social/jetstream) (WebSocket public)
- **Volume** : 568 454 avis Amazon + flux temps réel
- **Langues** : Principalement anglais (extensible multilingue via Transformers)

`ARCHITECTURE`

<p align="center"><img src="assets/arch-04.svg" alt="Architecture 04 : Amazon CSV + HN/Bluesky API → Nettoyage Polars DuckDB → NLP Pipeline TF-IDF Transformers → Topics → Dashboard Streamlit Plotly" width="100%" /></p>

`LIVRABLES`

1. **Collecteur temps réel** avec `httpx` sur une API réellement ouverte
2. **Baseline NLP** scikit-learn (TF-IDF + classification) pour un repère rapide
3. **Modèle sentiment** avec Transformers pré-entraînés (comparaison qualité vs latence)
4. **Extraction de topics** (points forts / irritants par produit)
5. **Dashboard Streamlit** déployé avec suivi des tendances

`RÉUSSITE`

- Macro F1 / Accuracy > 85 % sur classification de sentiment
- Extraction automatique des topics principaux par produit
- Dashboard filtrable actualisé automatiquement

`STACK`

- **Collecte** : `httpx`, APIs publiques
- **NLP** : scikit-learn, Hugging Face `transformers`
- **Data** : Polars ou pandas, DuckDB
- **Viz & Deploy** : Streamlit, Plotly, Docker

---

### 05 · Prévision énergétique

→ [Ouvrir la fiche projet](./05-energy-forecasting/)

`PROBLÈME`

Le gestionnaire de réseau doit équilibrer production et consommation. Une erreur coûte 100k€/heure. Objectif : prédire la demande à H+1 et H+24 avec intervalles de confiance.

`DONNÉES`

- **Source historique (US)** : [Hourly Energy Consumption (PJM)](https://www.kaggle.com/datasets/robikscube/hourly-energy-consumption) (10 ans horaires)
- **Alternative fraîche (France)** : [ODRÉ / RTE éCO2mix](https://odre.opendatasoft.com/) (consommation française récente et live)
- **Météo historique + live** : [Open-Meteo API](https://open-meteo.com/) (gratuit non-commercial, sans clé ni CB, archive horaire + prévisions)
- **Features** : Consommation (lags H-1, H-24, H-168), température, calendrier, jours fériés

`ARCHITECTURE`

<p align="center"><img src="assets/arch-05.svg" alt="Architecture 05 : Énergie + Open-Meteo API → Feature Engineering Polars Lags → StatsForecast LightGBM → API FastAPI Docker → Monitoring Grafana" width="100%" /></p>

`LIVRABLES`

1. **Pipeline données** alignant énergie et météo historique/live via Open-Meteo
2. **Feature engineering** temporel en Polars (lags, rolling, calendrier)
3. **Benchmark backtesté** (*rolling origin CV*) : baseline J-7 vs StatsForecast vs LightGBM quantiles
4. **API FastAPI** de prédiction H+1 / H+24 avec intervalles de confiance (P10/P50/P90)
5. **Monitoring** des performances et alertes sur dérive du MAPE

`RÉUSSITE`

- MAPE < 3 % pour H+1 en validation temporelle glissante
- API temps réel alimentée par la météo actuelle Open-Meteo
- Alertes sur prédictions anormales

`STACK`

- **Data** : Polars, DuckDB
- **Forecasting** : [StatsForecast (Nixtla)](https://nixtlaverse.nixtla.io/statsforecast/index.html), LightGBM / XGBoost
- **API & Deploy** : FastAPI, `httpx`, Docker
- **Monitoring** : Grafana ou Streamlit

<p align="center"><a id="data-analyst"></a><img src="assets/heading-data-analyst.svg" alt="Data Analyst : projets 6 à 10" width="100%" /></p>

### 06 · Dashboard KPIs e-commerce

→ [Ouvrir la fiche projet](./06-dashboard-kpis-ecommerce/)

`PROBLÈME`

La startup e-commerce n'a aucune visibilité sur ses performances. Excel ne suffit plus. Objectif : un modèle analytique propre et un dashboard professionnel partageable.

`DONNÉES`

- **Source** : [Online Retail Dataset (UCI)](https://archive.ics.uci.edu/dataset/352/online+retail)
- **Enrichissement** : [Faker](https://faker.readthedocs.io/) pour simuler un flux de commandes récentes
- **Volume** : 541 909 transactions (avec annulations et anomalies réelles à nettoyer)
- **Métriques** : CA net vs brut, panier moyen, rétention, cohortes, RFM

`ARCHITECTURE`

<p align="center"><img src="assets/arch-06.svg" alt="Architecture 06 : UCI Online Retail → ETL Python Polars pandas → Star Schema PostgreSQL DuckDB → BI Power BI Evidence → Publication lien public" width="100%" /></p>

`LIVRABLES`

1. **Pipeline ETL Python** nettoyant les anomalies (factures annulées, quantités négatives)
2. **Modèle en étoile** PostgreSQL ou DuckDB (`fact_sales`, dimensions clients/produits/temps)
3. **Dashboard Power BI** (mesures DAX) avec captures HD et documentation des règles métier
4. **Version publique cliquable** sur Tableau Public, Streamlit ou [Evidence](https://evidence.dev/) (Power BI Service gratuit bloque le partage public avec un email perso)

`RÉUSSITE`

- Chargement dashboard < 3 secondes
- KPIs standards e-commerce + RFM + cohortes complets
- Pipeline reproductible et démo consultable par un recruteur en 1 clic

`STACK`

- **ETL** : Python 3.11+, Polars ou pandas, SQLAlchemy
- **Database** : PostgreSQL ou DuckDB
- **BI & Publication** : Power BI Desktop (DAX), Tableau Public, [Evidence](https://evidence.dev/) ou Streamlit

---

### 07 · Cohortes app mobile

→ [Ouvrir la fiche projet](./07-cohort-analysis-mobile/)

`PROBLÈME`

L'app mobile perd 60 % des utilisateurs après J+1. Objectif : comprendre l'impact d'une friction d'onboarding et formuler des actions concrètes pour améliorer la rétention.

`DONNÉES`

- **Source** : [Mobile Games A/B Testing - Cookie Cats (Kaggle)](https://www.kaggle.com/datasets/mursideyarkin/mobile-games-ab-testing-cookie-cats)
- **Simulation events** : Générateur Python calibré sur le dataset pour enrichir en événements datés J+1..J+30
- **Volume** : 90 189 utilisateurs réels (`retention_1`, `retention_7`, `sum_gamerounds`, `version`) + events générés
- **Events** : Install, sessions, purchases, churn

`ARCHITECTURE`

<p align="center"><img src="assets/arch-07.svg" alt="Architecture 07 : Cookie Cats + Event Generator → Cohortes Polars DuckDB → Survie & A/B Lifelines scipy → Segmentation K-means → Rapport Marimo Plotly" width="100%" /></p>

`LIVRABLES`

1. **Analyse A/B rigoureuse** (`gate_30` vs `gate_40`, tests statistiques + bootstrap)
2. **Générateur d'events** réalistes calibrés sur les données réelles
3. **Matrices de cohortes & courbes de survie** avec `lifelines`
4. **Segmentation** comportementale des utilisateurs
5. **Notebook Marimo** interactif avec recommandations produit

`RÉUSSITE`

- Décision A/B statistiquement argumentée (p-value, IC, outliers traités)
- Identification de 3+ segments utilisateurs clairs
- Recommandations actionnables pour le PM

`STACK`

- **Analysis** : Polars, DuckDB, lifelines
- **Viz & Interactive** : Marimo, Plotly, seaborn
- **Stats** : scipy, scikit-learn

---

### 08 · Attribution multi-touch

→ [Ouvrir la fiche projet](./08-marketing-attribution/)

`PROBLÈME`

L'entreprise dépense sur plusieurs canaux sans savoir ce qui contribue réellement aux conversions au-delà du *last click*. Objectif : modèle d'attribution multi-touch pour optimiser le budget marketing.

`DONNÉES`

- **Source** : [Criteo Attribution Modeling Dataset](https://ailab.criteo.com/criteo-attribution-modeling-bidding-dataset/)
- **Volume** : 30 jours de trafic display réel (~16M impressions/clics/conversions, échantillonnable via DuckDB)
- **Alternative e-commerce** : Dataset public GA4 BigQuery (`bigquery-public-data.ga4_obfuscated_sample_ecommerce`)
- **Features** : Parcours utilisateur (`uid`), campagnes, timestamps, clics, coûts, conversions

`ARCHITECTURE`

<p align="center"><img src="assets/arch-08.svg" alt="Architecture 08 : Criteo Dataset Parquet → Parcours Users DuckDB Polars → Attribution Heuristiques Markov → Budget Optim scipy → Dashboard Evidence Power BI" width="100%" /></p>

`LIVRABLES`

1. **Reconstruction des parcours clients** avec DuckDB / Polars
2. **Modèles d'attribution** : heuristiques (first/last click, linear, time decay, U-shaped) + **chaînes de Markov** (*removal effect*)
3. **Analyse ROAS / CPA** comparative par canal/campagne
4. **Optimisation budget** sous contraintes avec `scipy.optimize`
5. **Dashboard Marketing** Evidence, Streamlit ou Power BI

`RÉUSSITE`

- Comparaison rigoureuse heuristiques vs modèle data-driven (Markov)
- Recommandations de réallocation budgétaire chiffrées
- Dashboard self-service compréhensible par des marketers

`STACK`

- **Data** : DuckDB, Polars (ou pandas)
- **Attribution & Optim.** : Python (chaînes de Markov), scipy
- **BI** : Evidence, Streamlit, Tableau Public ou Power BI

---

### 09 · People analytics : turnover

→ [Ouvrir la fiche projet](./09-people-analytics-turnover/)

`PROBLÈME`

L'entreprise a 25 % de turnover (vs 15 % marché). Chaque départ coûte 50k€. Objectif : prédire et prévenir les départs avec un modèle explicable.

`DONNÉES`

- **Source** : [IBM HR Analytics](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- **Benchmark marché** : [Adzuna API](https://developer.adzuna.com/) (gratuit avec clé API) pour comparer les salaires au marché
- **Volume** : 1 470 employés avec 35 variables
- **Features** : Satisfaction, heures sup (`OverTime`), salaire, promotion, distance

`ARCHITECTURE`

<p align="center"><img src="assets/arch-09.svg" alt="Architecture 09 : IBM HR CSV + Adzuna API → Stats & EDA Polars DuckDB → ML Explicable sklearn SHAP → Dashboard RH Streamlit → Actions et plan RH" width="100%" /></p>

`LIVRABLES`

1. **Analyse exploratoire** et tests statistiques (chi², Mann-Whitney/t-test, ANOVA)
2. **Benchmark salaires marché** via l'API Adzuna
3. **Modèle prédictif explicable** (scikit-learn + SHAP + audit de biais sensibles)
4. **Dashboard RH Streamlit** avec profils à risque et simulateur *what-if*
5. **Plan d'action RH** concret par segment

`RÉUSSITE`

- ROC-AUC > 0.85 en cross-validation stratifiée
- Explications SHAP globales et individuelles + audit d'équité
- App déployée sur Streamlit Community Cloud

`STACK`

- **Data & Stats** : Polars, DuckDB, scipy
- **ML** : scikit-learn, SHAP
- **Viz & Deploy** : Streamlit, Plotly, Streamlit Community Cloud

---

### 10 · Supply chain analytics

→ [Ouvrir la fiche projet](./10-supply-chain-analytics/)

`PROBLÈME`

Le distributeur subit 15 % de ruptures et 30 % de surstocks. Objectif : piloter la performance logistique, prévoir la demande et optimiser les niveaux de stock.

`DONNÉES`

- **Source** : [DataCo Smart Supply Chain (Kaggle)](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
- **Simulation** : Générateur Python pour niveaux de stock journaliers par entrepôt
- **Volume** : ~180 519 lignes de commandes sur 3 ans, 53 variables
- **Features** : Ventes, quantités, délais prévus vs réels, statuts de livraison, marges

`ARCHITECTURE`

<p align="center"><img src="assets/arch-10.svg" alt="Architecture 10 : DataCo CSV + Sim Stocks → Analytics SQL DuckDB Polars → Forecasting StatsForecast LightGBM → Stock Sécurité ABC/XYZ → Rapports Great Tables" width="100%" /></p>

`LIVRABLES`

1. **KPIs supply chain** en DuckDB (OTIF, taux de service, retards, rotation)
2. **Segmentation ABC/XYZ** des produits (valeur vs variabilité)
3. **Prévisions demande** multi-séries avec [StatsForecast](https://nixtlaverse.nixtla.io/statsforecast/index.html)
4. **Calculateur stock de sécurité** & point de commande optimal
5. **Rapports exécutifs** avec [Great Tables](https://posit-dev.github.io/great-tables/) + dashboard Streamlit

`RÉUSSITE`

- Matrice ABC/XYZ et calcul de stock de sécurité validés par simulation
- Prévisions backtestées (WAPE / MAE vs baseline naïve)
- Restitution claire pour une direction Supply Chain

`STACK`

- **Analytics** : DuckDB, Polars
- **Forecasting** : StatsForecast (Nixtla), LightGBM
- **Viz** : Great Tables, Plotly, Streamlit

<p align="center"><a id="data-engineer"></a><img src="assets/heading-data-engineer.svg" alt="Data Engineer : projets 11 à 15" width="100%" /></p>

### 11 · Pipeline crypto trading

→ [Ouvrir la fiche projet](./11-pipeline-crypto-trading/)

`PROBLÈME`

Analyser les cryptos nécessite des données historiques et live multi-sources fiables. Objectif : pipeline robuste pour 50+ cryptos séparant proprement batch orchestré et flux live.

`DONNÉES`

- **Historique & live (sans clé API)** : [Binance Spot API Docs](https://github.com/binance/binance-spot-api-docs) (REST klines + WebSocket public)
- **Métadonnées & market cap (batch horaire)** : [CoinGecko API](https://www.coingecko.com/en/api) ([Docs](https://docs.coingecko.com/)) — clé gratuite Demo (10k crédits/mois, donc appels en batch horaire, pas à la minute)
- **Volume** : 50+ paires USDT, historique Parquet + live WebSocket
- **Features** : OHLCV, volume, market cap, spread, volatilité réalisée

`ARCHITECTURE`

<p align="center"><img src="assets/arch-11.svg" alt="Architecture 11 : Binance WS/REST + CoinGecko Batch → Ingestion Python Airflow → Storage PostgreSQL Parquet → Agrégations Polars DuckDB → Serving FastAPI Docker" width="100%" /></p>

`LIVRABLES`

1. **DAGs Airflow idempotents** (cadence horaire/quotidienne pour backfill et métadonnées)
2. **Collector WebSocket Python** dédié au flux temps réel Binance (évite l'anti-pattern Airflow sub-minute)
3. **Storage PostgreSQL** (serving récent) + **Parquet partitionné** (historique)
4. **API REST FastAPI** pour servir les séries OHLCV et indicateurs
5. **Observabilité** : retry exponentiel, logs structurés et détection de trous temporels

`RÉUSSITE`

- Pipeline idempotent sans doublons avec gestion propre des rate limits (`429`)
- Séparation claire batch Airflow vs flux temps réel
- API performante (< 200 ms) prête pour du backtesting

`STACK`

- **Orchestration** : Apache Airflow
- **Storage** : PostgreSQL, Parquet
- **Processing** : Polars / DuckDB (ou PySpark)
- **API & Deploy** : FastAPI, Docker Compose

---

### 12 · ETL open data gouv

→ [Ouvrir la fiche projet](./12-etl-open-data-gouv/)

`PROBLÈME`

Les données publiques sont éparpillées sur plusieurs portails et mal harmonisées. Objectif : créer un data warehouse open data unifié avec contrôles qualité et API.

`DONNÉES`

- **Sources multiples** :
  - [data.gouv.fr — Référence API](https://guides.data.gouv.fr/api-de-data.gouv.fr/reference)
  - [Portail API INSEE](https://portail-api.insee.fr/)
  - [Opendatasoft Explore API v2](https://public.opendatasoft.com/api/v2/)
- **Volume** : 50+ datasets/ressources publics (démographie, DVF, énergie, entreprises)
- **Formats** : CSV, JSON, Parquet, APIs REST paginées

`ARCHITECTURE`

<p align="center"><img src="assets/arch-12.svg" alt="Architecture 12 : Open Data data.gouv INSEE → Ingestion dlt Python → Transform & Qualité DuckDB → Warehouse DuckDB Parquet → API FastAPI & Portail Datasette" width="100%" /></p>

`LIVRABLES`

1. **Sources `dlt` déclaratives** (pagination, incrémental, évolution de schéma)
2. **Modèle unifié DuckDB** joint sur les codes officiels géographiques (COG INSEE)
3. **Data quality** checks automatisés (schéma, complétude, volumes)
4. **API unifiée** FastAPI (OpenAPI + GraphQL optionnel)
5. **Data portal** d'exploration avec Datasette

`RÉUSSITE`

- 3 portails intégrés dans un schéma propre et documenté
- Mise à jour incrémentale quotidienne automatisée
- Documentation API et tests qualité verts

`STACK`

- **Ingestion** : Python 3.11+, [dlt (data load tool)](https://dlthub.com/docs/intro)
- **Storage** : DuckDB
- **Quality** : Great Expectations (ou tests SQL)
- **API & Portal** : FastAPI, Datasette

---

### 13 · Streaming Bluesky

→ [Ouvrir la fiche projet](./13-streaming-bluesky-analytics/)

`PROBLÈME`

Analyser les tendances sociales nécessite du traitement en flux continu. Objectif : pipeline temps réel de détection de tendances et d'analyse de sentiment sur Bluesky.

`DONNÉES`

- **Source streaming** : [Bluesky Jetstream](https://github.com/bluesky-social/jetstream) ([Doc Firehose](https://bsky.network/docs/advanced-guides/firehose/)) — WebSocket JSON public, sans authentification
- **Volume** : ~300–500 événements/seconde sur le flux complet, filtrable par collection (`post`, `like`, `repost`)
- **Features réelles** : Texte, langue, hashtags/facets, `did` auteur, timestamps — et événements `like`/`repost` séparés à agréger en streaming (pas de géoloc native sur Bluesky)

`ARCHITECTURE`

<p align="center"><img src="assets/arch-13.svg" alt="Architecture 13 : Bluesky Jetstream WS → Broker Redpanda Kafka → Streaming Spark Python → Storage PostgreSQL Redis → Dashboard Live Grafana Streamlit" width="100%" /></p>

`LIVRABLES`

1. **Producer** ingérant Jetstream vers des topics séparés (`posts` et `engagement`)
2. **Stream processing** avec fenêtres glissantes (5 min / 15 min) pour agréger mentions et likes
3. **Scoring sentiment léger** (scikit-learn / VADER / ONNX) sans saturer le consumer
4. **Storage PostgreSQL + Redis** pour historique et compteurs temps réel
5. **Dashboard live** Grafana ou Streamlit

`RÉUSSITE`

- Latence < 1 s par micro-batch
- Détection des trending topics et de leur polarité en direct
- Stack Docker Compose réellement lançable sur un laptop ([Redpanda](https://docs.redpanda.com/streaming/current/home/) ou Kafka)

`STACK`

- **Streaming** : Redpanda (compatible Kafka, léger) ou Apache Kafka, Spark Structured Streaming
- **NLP** : scikit-learn, modèles légers ONNX / Transformers
- **Storage** : PostgreSQL, Redis
- **Viz & Deploy** : Grafana (ou Streamlit), Docker Compose

---

### 14 · Data quality platform

→ [Ouvrir la fiche projet](./14-data-quality-platform/)

`PROBLÈME`

Les équipes data passent jusqu'à 40 % du temps à débugger des erreurs de qualité. Objectif : plateforme de monitoring automatisé avec tests de chaos pour détecter les anomalies avant la prod.

`DONNÉES`

- **Sources** : Tes propres projets data (ex. projets 01, 06 ou 12)
- **Simulation (chaos testing)** : Générateur Python injectant des anomalies contrôlées (nulls, doublons, rupture de schéma, drift)
- **Volume** : Multi-sources, multi-formats
- **Tests** : Schéma, distribution, fraîcheur, règles métier, drift ML

`ARCHITECTURE`

<p align="center"><img src="assets/arch-14.svg" alt="Architecture 14 : Sources + Chaos Generator → Profiling fg-data-profiling → Contrôles Great Expectations Soda → ML Drift Evidently AI → Alertes Metabase Slack" width="100%" /></p>

`LIVRABLES`

1. **Générateur d'anomalies (chaos)** pour prouver que tes tests attrapent les pannes
2. **Auto-profiling** avec [fg-data-profiling](https://github.com/Data-Centric-AI-Community/fg-data-profiling) *(ex-`ydata-profiling`)*
3. **Contrats de données** déclaratifs avec Great Expectations ou Soda
4. **Drift detection** ML (train vs serving) avec Evidently AI
5. **Dashboard qualité** + alerting multi-canal (Slack / Discord / email)

`RÉUSSITE`

- Détection > 95 % des anomalies injectées par le générateur de chaos
- Quality gate bloquant en CI/CD sur erreur critique
- Tableau de bord centralisé lisible par toute l'équipe

`STACK`

- **Profiling** : fg-data-profiling *(ex-ydata-profiling)*
- **Testing** : Great Expectations, Soda (ou Pandera)
- **Drift** : Evidently AI
- **Orchestration & Viz** : Prefect, Metabase (ou Streamlit)

---

### 15 · Modern data stack local

→ [Ouvrir la fiche projet](./15-modern-data-stack-local/)

`PROBLÈME`

Construire une infrastructure data moderne sans facture cloud pour apprendre. Objectif : stack complète reproductible tournant sur un laptop avec les outils du marché.

`DONNÉES`

- **NYC Taxi** : [TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) (Parquet mensuels)
- **E-commerce** : [Brazilian Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **IoT simulé** : Générateur Python pour chargements incrémentaux
- **Volume** : De quelques centaines de Mo en dev à 10 Go+ en benchmark

`ARCHITECTURE`

<p align="center"><img src="assets/arch-15.svg" alt="Architecture 15 : NYC TLC & Olist → Ingestion dlt Python → Warehouse PostgreSQL DuckDB → Transform dbt Tests SQL → Orchestration Airflow & BI Evidence" width="100%" /></p>

`LIVRABLES`

1. **Architecture complète** via Docker Compose + `Makefile`
2. **Pipeline d'ingestion** incrémental avec [dlt](https://dlthub.com/docs/intro) / Python
3. **Transformations dbt** propres (`staging` → `intermediate` → `marts`) + `dbt test` + `dbt docs`
4. **Warehouse** PostgreSQL (ou DuckDB)
5. **Orchestration Airflow** + couche BI ([Evidence](https://evidence.dev/), Metabase ou Tableau Public)

`RÉUSSITE`

- Stack complète démarrable en une commande (`docker compose up`)
- Modèles et tests dbt verts + lignage documenté
- CI GitHub Actions et README reproductible

`STACK`

- **Orchestration** : Apache Airflow
- **Ingestion** : Python 3.11+, dlt
- **Transform** : dbt Core
- **Database** : PostgreSQL (ou DuckDB)
- **BI & Containers** : Evidence / Metabase, Docker Compose

<p align="center"><a id="conseils"></a><img src="assets/heading-conseils.svg" alt="Conseils pour réussir" width="100%" /></p>

`CHOIX DU PROJET`

- **Aligne-toi sur ton objectif** : startup → full-stack, grand groupe → spécialisation
- **Commence petit** : MVP en 2 semaines, itère ensuite
- **Documente tout** : choix techniques, trade-offs, apprentissages

`DÉVELOPPEMENT`

- **Git from day 1** : commits atomiques, branches features, pull requests propres
- **Standards modernes** : `uv` pour l'environnement, `ruff` pour le lint/format, `pytest` pour les tests critiques
- **CI/CD** : GitHub Actions vert à chaque push (gratuit)
- **Données & reproductibilité** : scripts de téléchargement ou Parquet/DuckDB plutôt que des CSV géants dans Git

`UTILISER L'IA PROPREMENT`

- **Pilote, ne subis pas** : utilise les agents IA pour accélérer, pas pour coller du code que tu ne comprends pas
- **Vérifie chaque ligne** : fais passer tests, linter et cas limites (un LLM adore introduire du data leakage ou des APIs obsolètes)
- **Défends tes choix** : en entretien, tu dois pouvoir expliquer ton architecture et tes trade-offs sans prompt

`DOCUMENTATION`

- **README complet** : problème business, résultats chiffrés, démo GIF ou URL live
- **Setup guide** : lançable en 2 commandes maximum
- **Architecture** : diagrammes avec Mermaid
- **Retour d'expérience** : ce qui a marché, ce qui a cassé, ce que tu ferais différemment

`PRÉSENTATION`

- **Business first** : commence par l'impact
- **Démo live** : prépare une démo qui marche (URL publique ou vidéo courte)
- **Code walkthrough** : montre les parties intéressantes (pipeline, tests, CI)
- **Lessons learned** : sois honnête sur les difficultés

`POUR ALLER PLUS LOIN`

- **Contribue** à des projets open source data
- **Participe** aux compétitions Kaggle (top 50 %)
- **Partage** ton parcours et tes learnings sur LinkedIn, Substack ou ton blog
- **Streame** ou enregistre de courtes démos techniques

<p align="center"><a id="aller-plus-loin"></a><img src="assets/heading-aller-plus-loin.svg" alt="Tu veux aller plus loin ?" width="100%" /></p>

Ce repo te donne des idées de projets. Mais un projet que tu inventes seul ne ressemble pas à ce qu'on te demande en poste : pas de code hérité, pas de contrainte, personne pour te dire si c'est livrable.

<p align="center">
  <a href="https://www.mes-formations-data.fr/hard-mode?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=pimp-your-portfolio&amp;utm_content=hard-mode-cta"><img src="assets/hard-mode.svg" alt="Hard Mode, l'anti-bootcamp data en 10 semaines : Git en équipe, software engineering, dev agentique data. Voir le programme et candidater." width="100%" /></a>
</p>

Pour les data analysts et data scientists qui ont les bases et qui bloquent dès qu'il n'y a plus de guide.

`PLUTÔT EN AUTONOMIE ?`

| Ton besoin | La solution |
|---|---|
| **J'ai un week-end, je veux shipper 3 projets pros** | [ShipData, le boilerplate data](https://www.mes-formations-data.fr/formation/shipdata?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=shipdata) |
| **Je veux le système complet : GitHub + LinkedIn + stratégie** | [Portfolio Impactant, la formation complète](https://www.mes-formations-data.fr/formation/portfolio-impactant?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=portfolio-impactant) |
| **Je veux créer des apps Streamlit production-ready** | [Streamlit Unleashed, des apps que les recruteurs bookmarkent](https://www.mes-formations-data.fr/formation/streamlit-unleashed?utm_source=github&utm_medium=readme&utm_campaign=pimp-your-portfolio&utm_content=streamlit-unleashed) |

<p align="center"><a id="ressources"></a><img src="assets/heading-ressources.svg" alt="Ressources complémentaires" width="100%" /></p>

`APIS GRATUITES`

- [Public APIs](https://github.com/public-apis/public-apis) - Liste massive d'APIs gratuites
- [Frankfurter API](https://frankfurter.dev/) - Taux de change BCE gratuits sans clé
- [Open-Meteo](https://open-meteo.com/) - Météo historique et prévisions sans clé (non-commercial)
- [RapidAPI](https://rapidapi.com/hub) - Hub d'APIs avec free tier
- [JSONPlaceholder](https://jsonplaceholder.typicode.com/) - API de test

`DATASETS DE QUALITÉ`

- [Awesome Public Datasets](https://github.com/awesomedata/awesome-public-datasets)
- [Google Dataset Search](https://datasetsearch.research.google.com/)
- [Registry of Open Data on AWS](https://registry.opendata.aws/)
- [data.gouv.fr](https://www.data.gouv.fr/) - Portail officiel des données publiques françaises
- [Hugging Face Datasets](https://huggingface.co/datasets) - Hub communautaire open source (NLP, tabulaire, multimodal)

`OUTILS MODERNES`

- [DuckDB](https://duckdb.org/) - OLAP sur ton laptop
- [Polars](https://pola.rs/) - DataFrames ultra-rapides
- [dlt (data load tool)](https://dlthub.com/docs/intro) - Ingestion Python code-first
- [Marimo](https://marimo.io/) - Notebooks réactifs
- [Evidence](https://evidence.dev/) - BI as code
- [Great Tables](https://posit-dev.github.io/great-tables/) - Tableaux magnifiques

`POUR APPRENDRE`

- [DataTalks.Club](https://datatalks.club/) - Communauté et bootcamps gratuits
- [Made With ML](https://madewithml.com/) - MLOps best practices
- [Eugene Yan's Blog](https://eugeneyan.com/) - Applied ML
- [Locally Optimistic](https://locallyoptimistic.com/) - Data leadership

---

**Besoin d'aide ?** La communauté data est bienveillante. N'hésite pas à demander sur X ou LinkedIn :)

---

*Ce guide est vivant : les PR sont bienvenues pour ajouter un dataset ou une API, ou corriger un lien. Pour ta version perso d'un projet, crée ton propre dépôt (voir [Comment l'utiliser](#comment-lutiliser)).*
