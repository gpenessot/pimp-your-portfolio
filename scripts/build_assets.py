#!/usr/bin/env python3
"""Génère les SVG du README (titres, cartes projets, architectures, pastilles, carte Hard Mode).

Même identité visuelle que le profil github.com/gpenessot (Geist + Instrument Serif,
cartes sombres). Polices embarquées en base64 : GitHub affiche les SVG en <img>,
sans accès aux polices externes.

Si `fonttools` et `brotli` sont disponibles (ex. `uv run --with fonttools --with brotli
python scripts/build_assets.py`), chaque police est automatiquement réduite aux seuls
glyphes utilisés dans le SVG afin de diviser le poids total par ~5.

Usage :
    python scripts/build_assets.py
    uv run --with fonttools --with brotli python scripts/build_assets.py

Le README n'est pas généré : seuls les fichiers assets/*.svg sont réécrits.
"""

from __future__ import annotations

import base64
import html
import io
from pathlib import Path

try:
    from fontTools.subset import Options as SubsetOptions
    from fontTools.subset import Subsetter, load_font, save_font

    HAS_FONTTOOLS = True
except ImportError:
    HAS_FONTTOOLS = False

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"

FONT_BODY = "'Geist', ui-sans-serif, system-ui, -apple-system, sans-serif"
FONT_SERIF = "'Instrument Serif', Georgia, 'Times New Roman', serif"

ICON_SUBSTACK = (
    "M22.539 8.242H1.46V5.406h21.08v2.836z"
    "M1.46 10.812V24L12 18.11 22.54 24V10.812H1.46z"
    "M22.54 0H1.46v2.836h21.08V0z"
)

GROUPS = {
    "ds": ("Data Scientist", "#a78bfa"),
    "da": ("Data Analyst", "#e879f9"),
    "de": ("Data Engineer", "#34d399"),
}

# (numéro, groupe, titre, description <= 58 car., tag)
PROJECTS = [
    ("01", "ds", "Churn client télécom", "Repérer les clients à risque 3 mois avant leur départ", "XGBoost"),
    ("02", "ds", "Fraude bancaire temps réel", "Détecter 95 % des fraudes en moins de 50 ms", "FastAPI"),
    ("03", "ds", "Optimisation prix e-commerce", "+15 % de CA en ajustant les prix à l'élasticité", "scipy"),
    ("04", "ds", "Sentiment des avis produits", "Extraire points forts et faibles de milliers d'avis", "NLP"),
    ("05", "ds", "Prévision énergétique", "Prédire la demande électrique à H+1 et H+24", "StatsForecast"),
    ("06", "da", "Dashboard KPIs e-commerce", "Un vrai dashboard de KPIs quand Excel ne suffit plus", "Power BI"),
    ("07", "da", "Cohortes app mobile", "Comprendre pourquoi 60 % des users partent après J+1", "Polars"),
    ("08", "da", "Attribution multi-touch", "Savoir quel canal convertit pour piloter le budget", "Markov"),
    ("09", "da", "People analytics : turnover", "Prédire et prévenir les départs (25 % de turnover)", "SHAP"),
    ("10", "da", "Supply chain analytics", "Réduire ruptures (15 %) et surstocks (30 %)", "DuckDB"),
    ("11", "de", "Pipeline crypto trading", "Pipeline historique et live pour 50+ cryptos", "Airflow"),
    ("12", "de", "ETL open data gouv", "Unifier les données publiques dans un warehouse", "dlt"),
    ("13", "de", "Streaming Bluesky", "Sentiment en temps réel sur les sujets tendance", "Kafka"),
    ("14", "de", "Data quality platform", "Monitorer la qualité data au lieu de debugger", "Great Expectations"),
    ("15", "de", "Modern data stack local", "Une stack data complète qui tourne sur un laptop", "dbt"),
]

# (numéro, [(étape, outils), ...]) — 5 étapes par pipeline
ARCHITECTURES: dict[str, list[tuple[str, str]]] = {
    "01": [
        ("Kaggle CSV", "Telco Churn"),
        ("Feature Eng.", "pandas · sklearn"),
        ("ML Pipeline", "XGBoost · MLflow"),
        ("API REST", "FastAPI · Docker"),
        ("Dashboard", "Streamlit · Plotly"),
    ],
    "02": [
        ("CSV + Faker", "Flux simulé"),
        ("Feature Eng.", "pandas · sklearn"),
        ("ML Model", "XGBoost · PR-AUC"),
        ("Scoring API", "FastAPI · Redis"),
        ("Monitoring", "Prometheus · Grafana"),
    ],
    "03": [
        ("Olist CSV", "Frankfurter API"),
        ("Modélisation", "DuckDB · Polars"),
        ("Élasticité", "sklearn · XGBoost"),
        ("Optimisation", "scipy.optimize"),
        ("Simulateur PM", "Streamlit · Plotly"),
    ],
    "04": [
        ("Amazon CSV", "HN · Bluesky API"),
        ("Nettoyage", "Polars · DuckDB"),
        ("NLP Pipeline", "TF-IDF · Transformers"),
        ("Topics", "Clustering · Scores"),
        ("Dashboard", "Streamlit · Plotly"),
    ],
    "05": [
        ("Énergie + Météo", "Open-Meteo API"),
        ("Feature Eng.", "Polars · Lags"),
        ("Forecasting", "StatsForecast · LGBM"),
        ("API Prédiction", "FastAPI · Docker"),
        ("Monitoring", "Grafana · Alertes"),
    ],
    "06": [
        ("UCI Excel · CSV", "Online Retail"),
        ("ETL Python", "Polars · pandas"),
        ("Star Schema", "PostgreSQL · DuckDB"),
        ("BI / App", "Power BI · Evidence"),
        ("Publication", "Lien public"),
    ],
    "07": [
        ("Cookie Cats", "Event Generator"),
        ("Cohortes", "Polars · DuckDB"),
        ("Survie & A/B", "Lifelines · scipy"),
        ("Segmentation", "K-means"),
        ("Rapport", "Marimo · Plotly"),
    ],
    "08": [
        ("Criteo Dataset", "Parquet · GA4"),
        ("Parcours Users", "DuckDB · Polars"),
        ("Attribution", "Heuristiques · Markov"),
        ("Budget Optim.", "scipy.optimize"),
        ("Dashboard", "Evidence · Power BI"),
    ],
    "09": [
        ("IBM HR CSV", "Adzuna API"),
        ("Stats & EDA", "Polars · DuckDB"),
        ("ML Explicable", "sklearn · SHAP"),
        ("Dashboard RH", "Streamlit · Plotly"),
        ("Actions", "Alertes · Plan RH"),
    ],
    "10": [
        ("DataCo CSV", "Sim. Stocks"),
        ("Analytics SQL", "DuckDB · Polars"),
        ("Forecasting", "StatsForecast · LGBM"),
        ("Stock Sécurité", "ABC/XYZ · EOQ"),
        ("Rapports Ops", "Great Tables · App"),
    ],
    "11": [
        ("Binance · CG", "WS · REST Batch"),
        ("Ingestion", "Python · Airflow"),
        ("Storage", "PostgreSQL · Parquet"),
        ("Agrégations", "Polars · DuckDB"),
        ("Serving", "FastAPI · Docker"),
    ],
    "12": [
        ("Open Data", "data.gouv · INSEE"),
        ("Ingestion", "dlt · Python"),
        ("Transform", "DuckDB · Qualité"),
        ("Warehouse", "DuckDB · Parquet"),
        ("API & Portail", "FastAPI · Datasette"),
    ],
    "13": [
        ("Bluesky", "Jetstream WS"),
        ("Broker", "Redpanda · Kafka"),
        ("Streaming", "Spark · Python"),
        ("Storage", "PostgreSQL · Redis"),
        ("Dashboard Live", "Grafana · Streamlit"),
    ],
    "14": [
        ("Sources + Chaos", "Anomalies"),
        ("Profiling", "fg-data-profiling"),
        ("Contrôles", "GX · Soda"),
        ("ML Drift", "Evidently AI"),
        ("Alertes", "Metabase · Slack"),
    ],
    "15": [
        ("NYC TLC · Olist", "Parquet · CSV"),
        ("Ingestion", "dlt · Python"),
        ("Warehouse", "PostgreSQL · DuckDB"),
        ("Transform", "dbt · Tests SQL"),
        ("Orch. & BI", "Airflow · Evidence"),
    ],
}

# (fichier, partie serif, partie dégradé, libellé droite)
HEADINGS = [
    ("le-probleme", "Le", "problème.", "pourquoi ce repo"),
    ("ce-que-contient", "Ce que contient", "ce repo.", "15 projets · gratuit"),
    ("comment-lutiliser", "Comment", "l'utiliser.", "4 étapes"),
    ("qui-suis-je", "Qui", "suis-je ?", "Gaël Penessot"),
    ("data-scientist", "Data", "Scientist.", "projets 1 à 5"),
    ("data-analyst", "Data", "Analyst.", "projets 6 à 10"),
    ("data-engineer", "Data", "Engineer.", "projets 11 à 15"),
    ("conseils", "Conseils pour", "réussir.", "choix · dev · IA · doc"),
    ("aller-plus-loin", "Tu veux aller", "plus loin ?", "Hard Mode · formations"),
    ("ressources", "Ressources", "complémentaires.", "APIs · datasets · outils"),
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def _subset_woff2_b64(font_path: Path, text: str) -> str:
    if not HAS_FONTTOOLS or not text:
        return base64.b64encode(font_path.read_bytes()).decode("ascii")

    chars = "".join(sorted(set(text)))
    options = SubsetOptions()
    options.flavor = "woff2"
    options.layout_features = ["*"]
    font = load_font(str(font_path), options)
    try:
        subsetter = Subsetter(options=options)
        subsetter.populate(text=chars)
        subsetter.subset(font)
        buf = io.BytesIO()
        save_font(font, buf, options)
        return base64.b64encode(buf.getvalue()).decode("ascii")
    finally:
        font.close()


def font_css(text_by_font: dict[str, str]) -> str:
    faces = {
        "geist": ("Geist", "normal", "400 800", "geist-latin.woff2"),
        "serif": ("Instrument Serif", "italic", "400", "instrument-serif-italic-latin.woff2"),
    }
    rules = []
    for name, used_text in text_by_font.items():
        family, style, weight, file = faces[name]
        b64 = _subset_woff2_b64(FONTS / file, used_text)
        rules.append(
            f"@font-face{{font-family:'{family}';font-style:{style};font-weight:{weight};"
            f"src:url('data:font/woff2;base64,{b64}') format('woff2');}}"
        )
    return "<style>" + "".join(rules) + "</style>"


def text_width(text: str, size: float) -> int:
    # Largeur moyenne d'un glyphe Geist (~0.56 em), suffisant pour dimensionner une pastille.
    return round(len(text) * size * 0.56)


def svg_heading(serif: str, grad: str, right: str, gid: str) -> str:
    # Fond transparent : partie serif en gris neutre, lisible en thème clair comme sombre (~4.4:1).
    css = font_css({"geist": grad + right, "serif": serif})
    return f"""<svg viewBox="0 0 900 44" width="900" height="44" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {css}
    <linearGradient id="hg-{gid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#d946ef"/>
    </linearGradient>
  </defs>
  <text x="0" y="30" fill="#787880" font-family="{FONT_SERIF}" font-style="italic" font-size="30">{esc(serif)}<tspan fill="url(#hg-{gid})" font-family="{FONT_BODY}" font-style="normal" font-weight="700" font-size="25" dx="6">{esc(grad)}</tspan></text>
  <text x="900" y="28" text-anchor="end" fill="#787880" font-family="{FONT_BODY}" font-size="12.5">{esc(right)}</text>
  <line x1="0" y1="42" x2="900" y2="42" stroke="#787880" stroke-opacity="0.35" stroke-width="1"/>
</svg>
"""


def svg_project_card(num: str, group: str, title: str, desc: str, tag: str) -> str:
    accent = GROUPS[group][1]
    tag_w = text_width(tag, 12) + 22
    tag_x = 444 - 16 - tag_w
    css = font_css({"geist": num + title + desc + tag})
    return f"""<svg viewBox="0 0 444 84" width="444" height="84" xmlns="http://www.w3.org/2000/svg">
  <defs>{css}</defs>
  <rect x="0.5" y="0.5" width="443" height="83" rx="12" fill="#0e0e11" stroke="#27272a"/>
  <text x="18" y="32" font-family="{FONT_BODY}" font-size="14" font-weight="600"><tspan fill="{accent}" font-weight="700">{num}</tspan><tspan fill="#fafafa" dx="8">{esc(title)}</tspan></text>
  <rect x="{tag_x}" y="15" width="{tag_w}" height="22" rx="11" fill="#141417" stroke="#27272a"/>
  <text x="{tag_x + tag_w / 2:g}" y="30" text-anchor="middle" fill="{accent}" font-family="{FONT_BODY}" font-size="12" font-weight="500">{esc(tag)}</text>
  <text x="18" y="61" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="13">{esc(desc)}</text>
</svg>
"""


def svg_arch(group: str, steps: list[tuple[str, str]]) -> str:
    """Diagramme d'architecture horizontal statique (5 boîtes, sans overlay GitHub Mermaid)."""
    accent = GROUPS[group][1]
    assert len(steps) == 5, "svg_arch attend exactement 5 étapes"
    all_text = "".join(title + sub for title, sub in steps)
    css = font_css({"geist": all_text})

    box_w = 160
    gap = 25  # 5 * 160 + 4 * 25 = 900
    parts: list[str] = []

    for i, (title, sub) in enumerate(steps):
        x = i * (box_w + gap)
        cx = x + box_w / 2
        parts.append(
            f'  <rect x="{x + 0.5:g}" y="1.5" width="{box_w - 1}" height="71" rx="11" fill="#0e0e11" stroke="#27272a"/>'
        )
        parts.append(
            f'  <rect x="{cx - 16:g}" y="1.5" width="32" height="2.5" rx="1.25" fill="{accent}" fill-opacity="0.85"/>'
        )
        parts.append(
            f'  <text x="{cx:g}" y="33" text-anchor="middle" fill="#fafafa" font-family="{FONT_BODY}" font-size="12.5" font-weight="600">{esc(title)}</text>'
        )
        parts.append(
            f'  <text x="{cx:g}" y="53" text-anchor="middle" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="11">{esc(sub)}</text>'
        )
        if i < len(steps) - 1:
            ax1 = x + box_w + 5
            ax2 = x + box_w + gap - 6
            parts.append(
                f'  <line x1="{ax1}" y1="37" x2="{ax2 - 2}" y2="37" stroke="{accent}" stroke-opacity="0.75" stroke-width="1.6" stroke-linecap="round"/>'
            )
            parts.append(
                f'  <polyline points="{ax2 - 5},33 {ax2},37 {ax2 - 5},41" fill="none" stroke="{accent}" stroke-opacity="0.75" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
            )

    body = "\n".join(parts)
    return f"""<svg viewBox="0 0 900 74" width="900" height="74" xmlns="http://www.w3.org/2000/svg">
  <defs>{css}</defs>
{body}
</svg>
"""


def svg_group_label(label: str, color: str) -> str:
    text = f"{label} · 5 projets"
    w = text_width(text, 13) + 44
    css = font_css({"geist": text})
    return f"""<svg viewBox="0 0 {w} 28" width="{w}" height="28" xmlns="http://www.w3.org/2000/svg">
  <defs>{css}</defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="27" rx="13.5" fill="#141417" stroke="#27272a"/>
  <circle cx="15" cy="14" r="4" fill="{color}"/>
  <text x="28" y="18.5" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="13" font-weight="600">{esc(text)}</text>
</svg>
"""


def svg_pill(label: str, width: int, primary: bool = False, icon: str | None = None) -> str:
    fill, stroke, color = ("#ea782b", "#f59e5b", "#120f0d") if primary else ("#0e0e11", "#27272a", "#e4e4e7")
    icon_svg = (
        f'<svg x="13" y="8.5" width="13" height="13" viewBox="0 0 24 24"><path fill="#a78bfa" d="{icon}"/></svg>'
        if icon
        else ""
    )
    text_x = width / 2 + 8 if icon else width / 2
    weight = "700" if primary else "500"
    css = font_css({"geist": label})
    return f"""<svg viewBox="0 0 {width} 30" width="{width}" height="30" xmlns="http://www.w3.org/2000/svg">
  <defs>{css}</defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" rx="14.5" fill="{fill}" stroke="{stroke}"/>
  {icon_svg}
  <text x="{text_x:g}" y="19" text-anchor="middle" fill="{color}" font-family="{FONT_BODY}" font-size="12" font-weight="{weight}">{esc(label)}</text>
</svg>
"""


def svg_hard_mode() -> str:
    serif_text = "— l'anti-bootcamp data, les mains dans le cambouis"
    body_fragments = [
        "ANTI-BOOTCAMP · 10 SEMAINES",
        "Accompagnement 1:1",
        "2 entrées par mois",
        "Hard·Mode",
        "01 · GIT EN ÉQUIPE",
        "Branches, pull requests, revues",
        "de code et historique propre.",
        "02 · SOFTWARE ENGINEERING",
        "Tests, CI, architecture modulaire,",
        "qualité et mise en production.",
        "03 · DEV AGENTIQUE DATA",
        "Piloter des agents IA avec méthode,",
        "vérifier et défendre chaque ligne.",
        "Voir le programme et candidater",
        "1 PR/semaine · revue écrite sous 48h · 2 dépôts publics · CI verte · URL en prod",
    ]
    css = font_css({"geist": "".join(body_fragments), "serif": serif_text})
    return f"""<svg viewBox="0 0 900 248" width="900" height="248" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {css}
    <linearGradient id="hmBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#18120e"/>
      <stop offset="100%" stop-color="#0e0e11"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="247" rx="16" fill="url(#hmBg)" stroke="#352922"/>

  <rect x="32" y="24" width="234" height="25" rx="12.5" fill="rgba(234,120,43,0.16)" stroke="rgba(234,120,43,0.42)"/>
  <text x="149" y="40.5" text-anchor="middle" fill="#fdba74" font-family="{FONT_BODY}" font-size="11.5" font-weight="700">ANTI-BOOTCAMP · 10 SEMAINES</text>
  <rect x="276" y="24" width="154" height="25" rx="12.5" fill="rgba(255,255,255,0.05)" stroke="#352922"/>
  <text x="353" y="40.5" text-anchor="middle" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="12" font-weight="500">Accompagnement 1:1</text>
  <rect x="440" y="24" width="144" height="25" rx="12.5" fill="rgba(251,191,36,0.10)" stroke="rgba(251,191,36,0.28)"/>
  <text x="512" y="40.5" text-anchor="middle" fill="#fcd34d" font-family="{FONT_BODY}" font-size="12" font-weight="500">2 entrées par mois</text>

  <text x="32" y="88" fill="#fafafa" font-family="{FONT_BODY}" font-size="30" font-weight="800">Hard<tspan fill="#ea782b">·</tspan>Mode</text>
  <text x="204" y="87" fill="#d4d4d8" font-family="{FONT_SERIF}" font-style="italic" font-size="25">{esc(serif_text)}</text>

  <rect x="32" y="108" width="268" height="72" rx="12" fill="#191411" stroke="#352922"/>
  <text x="46" y="130" fill="#fb923c" font-family="{FONT_BODY}" font-size="11.5" font-weight="600" letter-spacing="0.6">01 · GIT EN ÉQUIPE</text>
  <text x="46" y="150" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Branches, pull requests, revues</text>
  <text x="46" y="167" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">de code et historique propre.</text>

  <rect x="316" y="108" width="268" height="72" rx="12" fill="#191411" stroke="#352922"/>
  <text x="330" y="130" fill="#fbbf24" font-family="{FONT_BODY}" font-size="11.5" font-weight="600" letter-spacing="0.6">02 · SOFTWARE ENGINEERING</text>
  <text x="330" y="150" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Tests, CI, architecture modulaire,</text>
  <text x="330" y="167" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">qualité et mise en production.</text>

  <rect x="600" y="108" width="268" height="72" rx="12" fill="#191411" stroke="#352922"/>
  <text x="614" y="130" fill="#c4b5fd" font-family="{FONT_BODY}" font-size="11.5" font-weight="600" letter-spacing="0.6">03 · DEV AGENTIQUE DATA</text>
  <text x="614" y="150" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Piloter des agents IA avec méthode,</text>
  <text x="614" y="167" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">vérifier et défendre chaque ligne.</text>

  <rect x="32" y="196" width="256" height="32" rx="10" fill="#ea782b"/>
  <text x="50" y="216.5" fill="#120f0d" font-family="{FONT_BODY}" font-size="13" font-weight="700">Voir le programme et candidater</text>
  <svg x="260" y="205" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#120f0d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>
  </svg>
  <text x="308" y="216.5" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12.5">1 PR/semaine · revue écrite sous 48h · 2 dépôts publics · CI verte · URL en prod</text>
</svg>
"""


def write(name: str, content: str) -> None:
    (ASSETS / name).write_text(content, encoding="utf-8")


def main() -> None:
    for num, group, title, desc, tag in PROJECTS:
        assert len(desc) <= 58, f"description trop longue pour la carte {num}"
        write(f"card-{num}.svg", svg_project_card(num, group, title, desc, tag))
        write(f"arch-{num}.svg", svg_arch(group, ARCHITECTURES[num]))
    for key, (label, color) in GROUPS.items():
        write(f"group-{key}.svg", svg_group_label(label, color))
    for file, serif, grad, right in HEADINGS:
        write(f"heading-{file}.svg", svg_heading(serif, grad, right, file))
    write("pill-hard-mode.svg", svg_pill("Hard Mode 1:1", 124, primary=True))
    write("pill-datagyver.svg", svg_pill("DataGyver · 1 500+", 162, icon=ICON_SUBSTACK))
    write("pill-site.svg", svg_pill("mes-formations-data.fr", 168))
    write("hard-mode.svg", svg_hard_mode())
    mode = "polices subsettées (fontTools)" if HAS_FONTTOOLS else "polices complètes"
    total_kb = sum(p.stat().st_size for p in ASSETS.glob("*.svg")) / 1024
    print(
        f"{len(PROJECTS)} cartes, {len(ARCHITECTURES)} architectures, {len(HEADINGS)} titres, "
        f"3 pastilles, 3 groupes, 1 carte Hard Mode ({mode}, {total_kb:.0f} Ko total)."
    )


if __name__ == "__main__":
    main()
