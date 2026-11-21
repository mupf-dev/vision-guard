#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 VisionGuard contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Erzeugt content/seiten/oberflaeche.md und content/en/seiten/interface.md aus der Bildliste unten.

Bilder: static/img/<name>.webp (groß) und <name>-sm.webp (Vorschau). Neue Aufnahme: Bilder ablegen,
Eintrag in SHOTS ergänzen, `python3 tools/galerie.py` und danach `./check-leaks.sh`.
"""
from __future__ import annotations

import html
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "static" / "img"

# (Datei, Titel DE, Text DE, Titel EN, Text EN)
SHOTS = [
    ("live-fokus", "Kamera im Fokus", "Einzelne Kamera mit Overlays, letzten Ereignissen und PTZ-Steuerkreuz – die aktuelle Ansicht als Grundstellung oder benannte Position speichern.",
     "Camera focus view", "Single camera with overlays, latest events and the PTZ control pad – save the current view as home position or as a named position."),
    ("notfall", "Notfallbanner", "Eine am Boden liegende Person löst eine wiederholte Meldung aus, bis jemand sie bestätigt.",
     "Emergency banner", "A person lying on the floor triggers a repeating alert until someone acknowledges it."),
    ("ereignisse", "Ereignisse", "Jedes verfolgte Objekt wird ein Ereignis mit Vorschaubild, Identität, Zonen, Regeln, Schnappschuss und Clip.",
     "Events", "Every tracked object becomes an event with thumbnail, identity, zones, rules, snapshot and clip."),
    ("identitaeten", "Identitäten", "Gesichter, Kennzeichen und Haustiere – benennen, Bruchstücke gesammelt zusammenführen oder den Nachtlauf machen lassen.",
     "Identities", "Faces, plates and pets – name them, merge fragments in bulk or let the nightly run do it."),
    ("gegenstaende", "Gegenstände", "Inventar mit offenem Vokabular je Raum: was zu sehen ist, wo es wahrscheinlich liegt und seit wann.",
     "Items", "Open-vocabulary inventory per room: what is visible, where it probably is and since when."),
    ("zeitmaschine", "Zeitmaschine", "Das Bildgedächtnis in eigenen Worten durchsuchen und Zeiträume mit Filmstreifen erhalten.",
     "Time machine", "Search the image memory in your own words and get time ranges with a filmstrip."),
    ("anwesenheit", "Anwesenheit", "Wer gerade wo ist – über Gesicht, Tiererkennung oder Wiedererkennung über Kameras hinweg.",
     "Presence", "Who is where right now – by face, pet recognition or re-identification across cameras."),
    ("tiere", "Tiertagebuch", "Besuche an Futter, Wasser und Katzenklo je Tier, verglichen mit dem üblichen Bereich.",
     "Pet diary", "Visits to food, water and litter box per pet, compared with the usual range."),
    ("vorraete", "Vorräte und Einkaufsliste", "Virtuelle Sensoren beobachten Vorräte; was leer ist, landet auf der Einkaufsliste.",
     "Supplies & shopping list", "Virtual sensors watch your supplies; empty ones land on the shopping list."),
    ("bestaetigen", "Bitte bestätigen", "Unsichere Erkennungen werden zu kurzen Ja/Nein-Fragen – beantwortet in der Oberfläche, per Push oder von einem KI-Agenten.",
     "Please confirm", "Uncertain detections become short yes/no questions – answered in the UI, via push or by an AI agent."),
    ("hinweise", "Benachrichtigungen", "Regeltreffer, Kamerazustand und Erinnerungen mit Zustellstatus der Push-Nachrichten.",
     "Notifications", "Rule hits, camera health and reminders with push delivery status."),
    ("berichte", "Tagesbericht", "Eine Zusammenfassung des Tages: Personen, Fahrzeuge, Tiere, Gegenstände und Regeln – auf Wunsch von einem Sprachmodell formuliert.",
     "Daily report", "A summary of the day: people, vehicles, animals, items and rules – optionally written by an LLM."),
    ("regel-editor", "Regeleditor", "Wo, was und wann – mit Bedingungen, Zeitplänen, Abklingzeit und Aktionen.",
     "Rule editor", "Where, what and when – with conditions, schedules, cooldown and actions."),
    ("regeln", "Regeln", "Jede Regel liest sich wie ein Satz: „Wenn eine unbekannte Person die Zone Tor betritt → Schnappschuss, Clip, MQTT“.",
     "Rules", "Each rule reads like a sentence: “When an unknown person enters zone Gate → snapshot, clip, MQTT”."),
    ("sensoren", "Virtuelle Sensoren", "Bildbereiche werden zu Schaltern: Helligkeit, Blinken, Referenzen, Anzahl, Füllstand oder eine Frage an das Vision-Modell.",
     "Virtual sensors", "Image regions become switches: brightness, blinking, references, item counts, fill level or a question to the vision model."),
    ("kameras", "Kameras", "Streams, Analyseparameter, Zonen, Gegenstände, Zustandsprüfung und PTZ je Kamera.",
     "Cameras", "Streams, analysis parameters, zones, items, health checks and PTZ per camera."),
    ("statistik", "Statistik", "Erkennungen je Stunde, Objektklasse und Kamera.",
     "Statistics", "Detections per hour, object class and camera."),
    ("system", "System", "Worker, GPU, Modelle und Verbindungen auf einen Blick.",
     "System", "Worker, GPU, models and connections at a glance."),
    ("einstellungen", "Einstellungen", "Aufbewahrung, Erkennungsschwellen, Nachtlauf, Push-Ziele, Fernseher, MQTT und mehr.",
     "Settings", "Retention, recognition thresholds, nightly run, push targets, TV, MQTT and more."),
]
PHONES = [("mobil-gegenstaende", "Gegenstände auf dem Handy", "Items on the phone"),
          ("mobil-identitaeten", "Identitäten auf dem Handy", "Identities on the phone")]

TEXT = {
    "de": dict(
        head="title: Die Oberfläche\nsummary: Rundgang durch die Weboberfläche von VisionGuard – Live-Ansicht, Ereignisse, Identitäten, Gegenstände, Zeitmaschine, Regeln, Sensoren, Verwaltung und Handyansicht.\nwide: ja\n",
        intro="Ein Rundgang durch die Weboberfläche, aufgenommen mit den Demodaten, die dem Frontend beiliegen – es sind keine echten Personen zu sehen. Ein Klick auf ein Bild öffnet die große Fassung. Die Oberfläche gibt es auf Englisch und Deutsch; die Aufnahmen zeigen die englische Fassung.",
        live=("Live-Ansicht", "Kacheln mit Erkennungen, Zonen und einem Live-Ereignisstrom."),
        sec_all=("rundgang", "Rundgang"), sec_phone=("handy", "Auf dem Handy"),
        phone_text="Die Oberfläche passt sich schmalen Bildschirmen an.",
    ),
    "en": dict(
        head="title: Interface\nsummary: A tour through the VisionGuard web interface – live view, events, identities, items, time machine, rules, sensors, administration and phone layout.\nwide: ja\nde: oberflaeche\n",
        intro="A tour through the web interface, recorded with the demo data that ships with the frontend – no real people are shown. Click an image to open the large version. The interface is available in English and German; the screenshots show the English version.",
        live=("Live view", "Tiles with detections, zones and a live event feed."),
        sec_all=("tour", "Tour"), sec_phone=("phone", "On the phone"),
        phone_text="The interface adapts to narrow screens.",
    ),
}


def dim(p: Path) -> tuple[int, int]:
    b = p.read_bytes()[:40]
    c = b[12:16]
    if c == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if c == b"VP8 ":
        w, h = struct.unpack("<HH", b[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if c == b"VP8L":
        v = int.from_bytes(b[21:25], "little")
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    raise SystemExit(f"{p}: kein WebP")


def fig(name: str, title: str, text: str, style: str = "", big: bool = False) -> str:
    sm = name if big else f"{name}-sm"
    w, h = dim(IMG / f"{sm}.webp")
    alt = html.escape(f"{title}: {text}" if text else title)
    cap = f"<strong>{html.escape(title)}.</strong> {html.escape(text)}" if text else f"<strong>{html.escape(title)}</strong>"
    st = f' style="{style}"' if style else ""
    return (f'<figure class="shot"{st}>\n  <a href="assets/img/{name}.webp"><img src="assets/img/{sm}.webp" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" alt="{alt}"></a>\n  <figcaption>{cap}</figcaption>\n</figure>')


def page(lang: str) -> str:
    t = TEXT[lang]
    de = lang == "de"
    out = [t["head"] + "---", "::: html", f'<p class="shot-intro">{html.escape(t["intro"])}</p>', ":::", ""]
    pre = "" if de else "../"
    out = [x.replace("assets/", pre + "assets/") for x in out]
    out += [f"## {t['live'][0]} {{#live}}", "", "::: html", fig("live", *t["live"], big=True).replace("assets/", pre + "assets/"), ":::", ""]
    out += [f"## {t['sec_all'][1]} {{#{t['sec_all'][0]}}}", "", "::: html", '<div class="shot-grid">']
    for n, td, xd, te, xe in SHOTS:
        out.append(fig(n, td if de else te, xd if de else xe).replace("assets/", pre + "assets/"))
    out += ["</div>", ":::", ""]
    out += [f"## {t['sec_phone'][1]} {{#{t['sec_phone'][0]}}}", "", t["phone_text"], "", "::: html", '<div class="shot-grid" style="max-width:44rem">']
    for n, td, te in PHONES:
        out.append(fig(n, td if de else te, "").replace("assets/", pre + "assets/"))
    out += ["</div>", ":::", ""]
    return "\n".join(out)


if __name__ == "__main__":
    (ROOT / "content/seiten/oberflaeche.md").write_text(page("de"), encoding="utf-8")
    (ROOT / "content/en/seiten/interface.md").write_text(page("en"), encoding="utf-8")
    print("oberflaeche.md und en/interface.md geschrieben")
