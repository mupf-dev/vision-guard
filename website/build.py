#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 VisionGuard contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Website von VisionGuard (KI-Videoanalyse) – Angaben der Website; der Generator ist der gemeinsame Kern site-kit (kit/sitekit.py).

Aufruf:  python3 build.py            # baut nach docs/
         python3 build.py --out DIR  # anderes Zielverzeichnis
Aufbau der Inhalte, Kopffelder und Prüfungen: README.md und tools/INHALTSREGELN.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import sitekit  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

SITE_NAME = "VisionGuard"
SITE_SHORT = "KI-Videoanalyse"
# Öffentliche Adresse (nur für Open-Graph-Angaben; alle Links der Seiten bleiben relativ)
SITE_URL = "https://mupf-dev.github.io/vision-guard/"
REPO_URL = "https://github.com/mupf-dev/vision-guard"
# Pfad der Website auf dem Server (nur für die 404-Seite, die GitHub Pages unter beliebigen Pfaden ausliefert).
BASE_PATH = "/vision-guard/"

LANGS = {
    "de": {
        "dir": "",
        "docs": "doku",
        "search": "suche.html",
        "index_json": "suche-index.json",
        "nav": [
            ("index.html", "Start"),
            ("funktionen.html", "Funktionen"),
            ("oberflaeche.html", "Oberfläche"),
            ("ki-agenten.html", "KI-Agenten"),
            ("sicherheit.html", "Sicherheit"),
            ("doku/index.html", "Doku"),
            ("schnellstart.html", "Schnellstart"),
            ("mitmachen.html", "Mitmachen"),
        ],
        "groups": [("konzept", "Konzepte"), ("betrieb", "Betrieb")],
        "t": {
            "skip": "Zum Inhalt springen", "menu": "Menü", "mainnav": "Hauptnavigation",
            "search": "Suche", "search_ph": "Suchen …", "home_label": "Startseite",
            "toc_label": "Inhalt dieser Seite", "toc_title": "Auf dieser Seite",
            "anchor": "Link zu diesem Abschnitt", "crumbs": "Brotkrumen", "start": "Start",
            "docs": "Dokumentation", "pager": "Weitere Seiten", "source": "Aufbereitet aus",
            "switch": "English", "switch_short": "EN", "switch_label": "English version of this page",
            "tagline": "Selbst gehostete KI-Videoanalyse für Netzwerkkameras – live auf der eigenen GPU, ohne Daueraufzeichnung und ohne Cloud.",
            "og_title": "VisionGuard – selbst gehostete KI-Videoanalyse",
            "foot_license": 'Dokumentation unter <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="license noopener">CC BY 4.0</a>, Code unter AGPL-3.0-or-later. Keine Cookies, kein Tracking, keine externen Ressourcen.',
            "foot_links": [("mitmachen.html#lizenz", "Lizenz"), ("mitmachen.html#sicherheit", "Sicherheitslücke melden"), (REPO_URL, "Quellcode"),
                           ("suche.html", "Suche"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")],
            "foot_nav": "Rechtliches und Service",
            "prefix_note": "Ein docker compose up für den ganzen Stack.",
            "docs_lead": "Aufbau, Konfiguration und Betrieb von VisionGuard – aufbereitet aus der README und den Dienst-Dokumentationen im Repository.",
            "docs_desc": "Architektur, Konfiguration und Betrieb von VisionGuard.",
            "docs_index_s": "Übersicht aller Konzepte und Betriebsthemen",
            "pages": "Seiten",
            "search_label": "Suchbegriff", "search_btn": "Suchen", "search_desc": "Volltextsuche",
            "search_noscript": 'Die Suche benötigt JavaScript. Alternativ: <a href="doku/index.html">Dokumentationsübersicht</a>.',
            "nf_title": "Seite nicht gefunden",
        },
    },
    "en": {
        "dir": "en/",
        "docs": "docs",
        "search": "search.html",
        "index_json": "search-index.json",
        "nav": [
            ("index.html", "Home"),
            ("features.html", "Features"),
            ("interface.html", "Interface"),
            ("ai-agents.html", "AI agents"),
            ("security.html", "Security"),
            ("docs/index.html", "Docs"),
            ("quickstart.html", "Quickstart"),
            ("contribute.html", "Contribute"),
        ],
        "groups": [("konzept", "Concepts"), ("betrieb", "Operations")],
        "t": {
            "skip": "Skip to content", "menu": "Menu", "mainnav": "Main navigation",
            "search": "Search", "search_ph": "Search …", "home_label": "Home",
            "toc_label": "Contents of this page", "toc_title": "On this page",
            "anchor": "Link to this section", "crumbs": "Breadcrumb", "start": "Home",
            "docs": "Docs", "pager": "More pages", "source": "Adapted from",
            "switch": "Deutsch", "switch_short": "DE", "switch_label": "Deutsche Fassung dieser Seite",
            "tagline": "Self-hosted AI video analytics for network cameras – live on your own GPU, without continuous recording and without a cloud.",
            "og_title": "VisionGuard – self-hosted AI video analytics",
            "foot_license": 'Documentation under <a href="https://creativecommons.org/licenses/by/4.0/deed.en" rel="license noopener">CC BY 4.0</a>, code under AGPL-3.0-or-later. No cookies, no tracking, no third-party resources.',
            "foot_links": [("contribute.html#license", "License"), ("contribute.html#security", "Report a vulnerability"), (REPO_URL, "Source code"),
                           ("search.html", "Search"), ("legal-notice.html", "Legal notice"), ("privacy.html", "Privacy policy")],
            "foot_nav": "Legal and service",
            "prefix_note": "One docker compose up for the whole stack.",
            "docs_lead": "Architecture, configuration and operation of VisionGuard – adapted from the README and the service documentation in the repository.",
            "docs_desc": "Architecture, configuration and operation of VisionGuard.",
            "docs_index_s": "Overview of all concepts and operations topics",
            "pages": "Pages",
            "search_label": "Search term", "search_btn": "Search", "search_desc": "Full-text search",
            "search_noscript": 'Search needs JavaScript. Alternatively, browse the <a href="docs/index.html">documentation overview</a>.',
            "nf_title": "Page not found",
        },
    },
}

# Logo (Inline-SVG, 32×32): Klassen logo-bg (Akzentfläche), logo-cloud (Kontur), logo-wire (Linien), logo-dots (Punkte)
LOGO_SVG = (
    '<svg class="logo" viewBox="0 0 32 32" width="28" height="28" aria-hidden="true" focusable="false">'
    '<rect width="32" height="32" rx="6" class="logo-bg"/>'
    '<path d="M16 26s8-4 8-10V9l-8-3-8 3v7c0 6 8 10 8 10z" class="logo-wire" fill="none" style="stroke-width:2.2" stroke-linejoin="round"/>'
    '<path d="m12.5 16 2.5 2.5 4.5-4.5" class="logo-wire" fill="none" style="stroke-width:2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
)

# Umbruchstellen der Kopfzeile (px): kompakt, enger, Menü-Schalter – abhängig von der Länge der Navigation.
# Werte so wählen, dass die Kopfzeile bis zur dritten Stelle einzeilig bleibt (im Browser schmaler ziehen).
NAV_BREAKPOINTS = (1320, 1220, 1140)

sitekit.configure(
    root=ROOT, site_name=SITE_NAME, site_short=SITE_SHORT, base_path=BASE_PATH,
    stage="", site_url=SITE_URL, og_image="assets/img/live.webp",
    nav_breakpoints=NAV_BREAKPOINTS, langs=LANGS, logo_svg=LOGO_SVG,
)

if __name__ == "__main__":
    sys.exit(sitekit.run())
