#!/usr/bin/env python3
"""Génère les SVG du README (titres, cartes projets, pastilles, carte Hard Mode).

Même identité visuelle que le profil github.com/gpenessot (Geist + Instrument Serif,
cartes sombres). Polices embarquées en base64 : GitHub affiche les SVG en <img>,
sans accès aux polices externes.

Usage : python scripts/build_assets.py
Le README n'est pas généré : seuls les fichiers assets/*.svg sont réécrits.
"""

from __future__ import annotations

import base64
import html
from pathlib import Path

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
    ("05", "ds", "Prévision énergétique", "Prédire la demande électrique à H+1 et H+24", "Prophet"),
    ("06", "da", "Dashboard KPIs e-commerce", "Un vrai dashboard de KPIs quand Excel ne suffit plus", "Power BI"),
    ("07", "da", "Cohortes app mobile", "Comprendre pourquoi 60 % des users partent après J+1", "Polars"),
    ("08", "da", "Attribution multi-touch", "Savoir quel canal convertit pour piloter le budget", "PostgreSQL"),
    ("09", "da", "People analytics : turnover", "Prédire et prévenir les départs (25 % de turnover)", "SHAP"),
    ("10", "da", "Supply chain analytics", "Réduire ruptures (15 %) et surstocks (30 %)", "DuckDB"),
    ("11", "de", "Pipeline crypto trading", "Pipeline historique et live pour 50+ cryptos", "Airflow"),
    ("12", "de", "ETL open data gouv", "Unifier les données publiques dans un warehouse", "Airbyte"),
    ("13", "de", "Streaming Bluesky", "Sentiment en temps réel sur les sujets tendance", "Kafka"),
    ("14", "de", "Data quality platform", "Monitorer la qualité data au lieu de debugger", "Great Expectations"),
    ("15", "de", "Modern data stack local", "Une stack data complète qui tourne sur un laptop", "dbt"),
]

# (fichier, partie serif, partie dégradé, libellé droite)
HEADINGS = [
    ("le-probleme", "Le", "problème.", "pourquoi ce repo"),
    ("ce-que-contient", "Ce que contient", "ce repo.", "15 projets · gratuit"),
    ("comment-lutiliser", "Comment", "l'utiliser.", "4 étapes"),
    ("qui-suis-je", "Qui", "suis-je ?", "Gaël Penessot"),
    ("data-scientist", "Data", "Scientist.", "projets 1 à 5"),
    ("data-analyst", "Data", "Analyst.", "projets 6 à 10"),
    ("data-engineer", "Data", "Engineer.", "projets 11 à 15"),
    ("conseils", "Conseils pour", "réussir.", "choix · dev · doc · démo"),
    ("aller-plus-loin", "Tu veux aller", "plus loin ?", "Hard Mode · formations"),
    ("ressources", "Ressources", "complémentaires.", "APIs · datasets · outils"),
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def font_css(*names: str) -> str:
    faces = {
        "geist": ("Geist", "normal", "400 800", "geist-latin.woff2"),
        "serif": ("Instrument Serif", "italic", "400", "instrument-serif-italic-latin.woff2"),
    }
    rules = []
    for name in names:
        family, style, weight, file = faces[name]
        b64 = base64.b64encode((FONTS / file).read_bytes()).decode("ascii")
        rules.append(
            f"@font-face{{font-family:'{family}';font-style:{style};font-weight:{weight};"
            f"src:url('data:font/woff2;base64,{b64}') format('woff2');}}"
        )
    return "<style>" + "".join(rules) + "</style>"


def text_width(text: str, size: float) -> int:
    # ponytail: largeur moyenne d'un glyphe Geist (~0.56 em), suffisant pour dimensionner une pastille.
    return round(len(text) * size * 0.56)


def svg_heading(serif: str, grad: str, right: str, gid: str) -> str:
    # Fond transparent : partie serif en gris neutre, lisible en thème clair comme sombre (~4.4:1).
    return f"""<svg viewBox="0 0 900 44" width="900" height="44" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {font_css("geist", "serif")}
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
    return f"""<svg viewBox="0 0 444 84" width="444" height="84" xmlns="http://www.w3.org/2000/svg">
  <defs>{font_css("geist")}</defs>
  <rect x="0.5" y="0.5" width="443" height="83" rx="12" fill="#0e0e11" stroke="#27272a"/>
  <text x="18" y="32" font-family="{FONT_BODY}" font-size="14" font-weight="600"><tspan fill="{accent}" font-weight="700">{num}</tspan><tspan fill="#fafafa" dx="8">{esc(title)}</tspan></text>
  <rect x="{tag_x}" y="15" width="{tag_w}" height="22" rx="11" fill="#141417" stroke="#27272a"/>
  <text x="{tag_x + tag_w / 2:g}" y="30" text-anchor="middle" fill="{accent}" font-family="{FONT_BODY}" font-size="12" font-weight="500">{esc(tag)}</text>
  <text x="18" y="61" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="13">{esc(desc)}</text>
</svg>
"""


def svg_group_label(label: str, color: str) -> str:
    text = f"{label} · 5 projets"
    w = text_width(text, 13) + 44
    return f"""<svg viewBox="0 0 {w} 28" width="{w}" height="28" xmlns="http://www.w3.org/2000/svg">
  <defs>{font_css("geist")}</defs>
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
    return f"""<svg viewBox="0 0 {width} 30" width="{width}" height="30" xmlns="http://www.w3.org/2000/svg">
  <defs>{font_css("geist")}</defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" rx="14.5" fill="{fill}" stroke="{stroke}"/>
  {icon_svg}
  <text x="{text_x:g}" y="19" text-anchor="middle" fill="{color}" font-family="{FONT_BODY}" font-size="12" font-weight="{weight}">{esc(label)}</text>
</svg>
"""


def svg_hard_mode() -> str:
    # Reprise de la carte du profil ; libellés en Geist (pas de JetBrains Mono, 31 Ko de moins).
    return f"""<svg viewBox="0 0 900 248" width="900" height="248" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {font_css("geist", "serif")}
    <linearGradient id="hmBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#18120e"/>
      <stop offset="100%" stop-color="#0e0e11"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="247" rx="16" fill="url(#hmBg)" stroke="#352922"/>

  <rect x="32" y="24" width="214" height="25" rx="12.5" fill="rgba(234,120,43,0.16)" stroke="rgba(234,120,43,0.42)"/>
  <text x="48" y="40.5" fill="#fdba74" font-family="{FONT_BODY}" font-size="11.5" font-weight="700">ANTI-BOOTCAMP · 10 SEMAINES</text>
  <rect x="256" y="24" width="154" height="25" rx="12.5" fill="rgba(255,255,255,0.05)" stroke="#352922"/>
  <text x="272" y="40.5" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="12" font-weight="500">Accompagnement 1:1</text>
  <rect x="420" y="24" width="144" height="25" rx="12.5" fill="rgba(251,191,36,0.10)" stroke="rgba(251,191,36,0.28)"/>
  <text x="436" y="40.5" fill="#fcd34d" font-family="{FONT_BODY}" font-size="12" font-weight="500">2 entrées par mois</text>

  <text x="32" y="88" fill="#fafafa" font-family="{FONT_BODY}" font-size="30" font-weight="800">Hard<tspan fill="#ea782b">·</tspan>Mode</text>
  <text x="204" y="87" fill="#d4d4d8" font-family="{FONT_SERIF}" font-style="italic" font-size="25">— l&apos;anti-bootcamp data, les mains dans le cambouis</text>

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
    for key, (label, color) in GROUPS.items():
        write(f"group-{key}.svg", svg_group_label(label, color))
    for file, serif, grad, right in HEADINGS:
        write(f"heading-{file}.svg", svg_heading(serif, grad, right, file))
    write("pill-hard-mode.svg", svg_pill("Hard Mode 1:1", 124, primary=True))
    write("pill-datagyver.svg", svg_pill("DataGyver · 1 500+", 162, icon=ICON_SUBSTACK))
    write("pill-site.svg", svg_pill("mes-formations-data.fr", 168))
    write("hard-mode.svg", svg_hard_mode())
    print(f"{len(PROJECTS)} cartes, {len(HEADINGS)} titres, 3 pastilles, 3 groupes, 1 carte Hard Mode.")


if __name__ == "__main__":
    main()
