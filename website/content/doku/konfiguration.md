title: Konfiguration
summary: Die Einstellungen in .env – Ports, Anmeldung, Schlüssel, Demo, Compose-Profile, MQTT, Ringpuffer, Zeitzone und MCP-Hosts.
group: betrieb
order: 20
quelle: README im Repository
---
Die Grundeinstellungen stehen in der Datei `.env` im Wurzelverzeichnis (Vorlage: `.env.example`). Alles Weitere –
Kameras, Zonen, Regeln, Aufbewahrung, Push-Ziele, Fernseher – wird in der Oberfläche unter *Verwaltung* eingestellt.

## Variablen {#variablen}

| Variable | Standard | Bedeutung |
|---|---|---|
| `HTTP_PORT` | `8080` | Port der Oberfläche |
| `ADMIN_USER` / `ADMIN_PASSWORD` | `admin` / `admin` | Anmeldung. Bei schwachem Passwort nur aus privaten Netzen; höchstens 5 Fehlversuche pro Minute und IP |
| `SECRET_KEY` | `change-me-please` | signiert Sitzungs-Cookies, Hashes der API-Schlüssel und Medienlinks. **Pflicht:** mindestens 32 Zeichen, sonst startet das Backend nicht |
| `POSTGRES_PASSWORD` | `vg` | Datenbank |
| `DEMO_CAMERAS` | `1` | Demokameras beim ersten Start anlegen |
| `COMPOSE_PROFILES` | `demo` | startet den Dienst `testcam`; `demo,vlm` startet zusätzlich das Vision-Modell |
| `MQTT_PORT` | `1883` | externer MQTT-Port (anonym, **nur lesend**; schreiben nur im Docker-Netz) |
| `VG_PUBLIC_DOCS` | `0` | `1` = API-Dokumentation unter `/api/docs` ohne Anmeldung |
| `BUFFER_SIZE` | `1g` | RAM (tmpfs) für den Clip-Ringpuffer |
| `TZ` | `Europe/Berlin` | Zeitzone für Zeitpläne |
| `MCP_ALLOWED_HOSTS` | leer | erlaubte Hostnamen für `/mcp`, durch Komma getrennt (z. B. `vg.example.org,localhost`); leer = keine Prüfung |

Weitere Variablen des Workers (Modelle, Stapelgröße, Hardware-Dekodierung mit NVDEC) beschreibt
`worker/README.md` im Repository.

## Ohne Demo betreiben {#ohne-demo}

```sh
DEMO_CAMERAS=0
COMPOSE_PROFILES=
```

Wer das Vision-Modell nutzen möchte, setzt `COMPOSE_PROFILES=vlm`. Ohne dieses Profil fehlen nach einem Neustart
„Die Kamera fragen“ und die Bildsensoren.

## Ringpuffer bemessen {#ringpuffer}

`BUFFER_SIZE` legt fest, wie viel Arbeitsspeicher (tmpfs) der Worker für die letzten Sekunden aller Kameras
reservieren darf. Aus diesem Puffer entstehen Clips, wenn eine Regel sie verlangt. Bei vielen oder hochauflösenden
Kameras den Wert erhöhen.

## Zugriff von außen {#aussen}

- `HTTP_PORT` nicht direkt ins Internet freigeben, sondern hinter einen Reverse-Proxy mit TLS oder einen Tunnel
  stellen.
- `MCP_ALLOWED_HOSTS` auf den öffentlichen Namen setzen und in den Einstellungen `public_base_url` (z. B.
  `https://vg.example.org`) eintragen, damit Bildlinks in Antworten absolut sind.
- `VG_PUBLIC_DOCS` auf `0` lassen.

## Datenschutzrelevante Einstellungen {#datenschutz}

Unter *Verwaltung → Einstellungen* und je Kamera:

- Identifikation (Gesichter, Kennzeichen) je Kamera ein- oder ausschalten
- Aufbewahrungsfristen getrennt für Ereignisse, Medien (Schnappschüsse und Clips), Gegenstände, Zeitmaschine,
  Benachrichtigungen, Sensordaten und Kamerafragen
- Zeitmaschine je Kamera ein- oder ausschalten
- Cloud-Modelle sind je Kamera ausdrücklich freizugeben

Mehr dazu unter [Datenschutz & Sicherheit](../sicherheit.html).
