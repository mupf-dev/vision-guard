title: Schnellstart
summary: VisionGuard mit Docker Compose starten – Voraussetzungen, Demo mit simulierten Kameras, eigene Kameras und YouTube-Livestreams.
toc: ja
---
## Voraussetzungen {#voraussetzungen}

- Docker mit Compose v2
- NVIDIA-GPU mit dem [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/);
  `docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi` muss funktionieren.
  Das Worker-Image nutzt **CUDA 12.4**, der Treiber muss mindestens Version 550 haben.
- Rund 15 GB Speicherplatz für Images und etwa 400 MB für Modelle (werden beim ersten Start in das Volume `models`
  geladen)

## Starten {#starten}

```sh
git clone https://github.com/mupf-dev/vision-guard.git
cd vision-guard
cp .env.example .env              # Admin-Passwort und SECRET_KEY setzen: SECRET_KEY=$(openssl rand -hex 32)
./testcam/download-videos.sh      # nur für die Demokameras nötig
docker compose up -d --build
```

Die Oberfläche läuft unter **http://localhost:8080** (Anmeldung aus `.env`, Standard `admin` / `admin`).

Beim ersten Start legt das Backend zwei Demokameras und zwei Beispielregeln an (`DEMO_CAMERAS=1`). Ohne Demo:
in `.env` `DEMO_CAMERAS=0` und `COMPOSE_PROFILES=` setzen. Mit `COMPOSE_PROFILES=demo,vlm` startet zusätzlich das
Vision-Modell für „Die Kamera fragen“ und Bildsensoren.

## Eigene Kamera hinzufügen {#kamera}

*Verwaltung → Kameras → Kamera hinzufügen:*

- **URL:** Hauptstream für Live-Ansicht, Schnappschüsse und Clips, z. B. bei Reolink
  `rtsp://user:pass@192.0.2.10:554/h264Preview_01_main`
- **Detect-URL** (empfohlen): Substream mit niedriger Auflösung für die KI, z. B. `…/h264Preview_01_sub`. Das spart
  bei vielen Kameras viel CPU beim Dekodieren.

## YouTube-Livestreams {#youtube}

Auch ein YouTube-Livelink kann als Kamera-URL dienen, etwa öffentliche Stadt- oder Verkehrskameras. Das Backend
ermittelt nur die aktuelle Streamadresse mit `yt-dlp`; das Video wird live ausgewertet und **nicht gespeichert**. Für
öffentliche Webcams Gesichts- und Kennzeichenerkennung abschalten (DSGVO).

## Leistung {#leistung}

Gemessen auf einer RTX 4080 Laptop-GPU: 16 Kameras × 5 Bilder/s, also 80 Bilder/s insgesamt, bei 20–35 %
GPU-Last, 1,9 GB Grafikspeicher und etwa 4,3 GB RAM. Bei hochauflösenden Kameras wird das Dekodieren auf der CPU
zum Engpass – dann einen Substream als Detect-URL verwenden.

## Weiter {#weiter}

- Alle Einstellungen in `.env`: [Konfiguration](doku/konfiguration.html)
- Aufbau und Dienste: [Architektur](doku/architektur.html)
- KI-Agenten anbinden: [KI-Agenten](ki-agenten.html)
