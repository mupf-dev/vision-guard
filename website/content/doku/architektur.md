title: Architektur
summary: Die Dienste von VisionGuard und wie sie zusammenspielen – go2rtc, GPU-Worker, Backend, MQTT, Datenbank, Vision-Modell und MCP-Server.
group: konzept
order: 10
quelle: README und CONTRACT.md im Repository
---
VisionGuard besteht aus mehreren Docker-Diensten, die ein gemeinsames `docker-compose.yml` startet. Alle
Schnittstellen zwischen den Diensten – MQTT-Themen, REST-Endpunkte, Datenformate – sind in einem verbindlichen
Vertrag (`CONTRACT.md`) beschrieben. Änderungen laufen immer über diesen Vertrag, danach werden alle betroffenen
Dienste angepasst.

## Überblick {#ueberblick}

```text
 Kameras (RTSP) ──▶ go2rtc ──WebRTC/MSE──▶ Browser (React-UI, nginx)
                      │                         ▲  REST + WebSocket
                      │ RTSP (Substream)        │
                      ▼                         │
                 worker (GPU) ──MQTT──▶ mosquitto ◀──▶ backend (FastAPI) ──▶ PostgreSQL (pgvector)
                 YOLO11, ByteTrack,        ▲           Regeln, Ereignisse,   Medien-Volume
                 Gesicht/Kennz./Tier,      │ GPU-      Identitäten,          (Schnappschüsse/Clips)
                 YOLOE-Gegenstände, Pose,  │ Leihe     Gegenstände, Auth
                 RAM-Ringpuffer für Clips  │                ▲
                                     vlm (Vision-Modell)    │ REST
                                                        mcp (KI-Agenten, /mcp)
```

## Dienste {#dienste}

| Dienst | Technik | Aufgabe |
|---|---|---|
| `frontend` | React 19, TypeScript, Vite, nginx | Oberfläche und Reverse-Proxy für alle anderen Dienste |
| `backend` | Python 3.12, FastAPI, SQLAlchemy, paho-mqtt | Regeln, Ereignisse, Identitäten, Gegenstände, Benachrichtigungen, Anmeldung |
| `worker` | PyTorch 2.5 / CUDA 12.4, Ultralytics YOLO11, supervision, InsightFace, fast-alpr, timm | Erkennung, Tracking, Identifikation, Ringpuffer für Clips |
| `mcp` | MCP-Server (Streamable HTTP) | Zugang für KI-Agenten unter `/mcp` |
| `vlm` | lokales Vision-Modell | „Die Kamera fragen“ und Bildsensoren; leiht sich die GPU vom Worker (Compose-Profil `vlm`) |
| `go2rtc` | go2rtc | Restreaming – eine Verbindung je Kamera |
| `mosquitto` | MQTT-Broker | intern 1883 mit vollem Zugriff, nach außen ein eigener, nur lesender Listener |
| `db` | PostgreSQL 17 mit pgvector | Daten, Merkmalsvektoren für Identitäten und Zeitmaschine |
| `testcam` | simulierte RTSP-Kameras | Demodaten (Compose-Profil `demo`) |

## Bildweg {#bildweg}

1. **Eine Verbindung je Kamera.** go2rtc holt den Haupt- und optional den Substream. Der Browser bekommt das Bild per
   WebRTC oder MSE, der Worker per RTSP – die Kamera selbst sieht nur einen Abnehmer.
2. **Erkennung im Stapel.** Der Worker sammelt Bilder aller Kameras und schickt sie gebündelt durch YOLO11. ByteTrack
   verknüpft die Erkennungen zu Tracks. Je Track laufen bei Bedarf Gesichts-, Kennzeichen- und Tiererkennung, dazu
   das Pose-Modell und die Gegenstandserkennung mit offenem Vokabular.
3. **Ringpuffer statt Aufzeichnung.** Die letzten Sekunden jeder Kamera liegen in einem RAM-Puffer (tmpfs, Größe
   `BUFFER_SIZE`). Nur wenn eine Regel einen Clip verlangt, wird daraus eine Datei.
4. **Ereignisse über MQTT.** Der Worker meldet Tracks, Erkennungen und Zustände an den Broker; das Backend abonniert
   sie, speichert Ereignisse und wertet die Regeln aus.
5. **Aktionen.** Das Backend erzeugt Schnappschüsse und Clips, verschickt Push-Nachrichten, veröffentlicht MQTT-Texte,
   ruft Webhooks auf, schwenkt Kameras oder zeigt ein Bild auf dem Fernseher.

## GPU-Leihe {#gpu}

Worker und Vision-Modell teilen sich eine GPU. Fragt jemand die Kamera oder misst ein Bildsensor, leiht sich der
Dienst `vlm` die GPU kurz vom Worker aus. So bleibt die Erkennung auch auf einer einzelnen Grafikkarte flüssig.

## Oberfläche und Proxy {#oberflaeche}

nginx im Dienst `frontend` liefert die React-Oberfläche aus und leitet `/api`, den WebSocket, die Streams von go2rtc
und `/mcp` an die jeweiligen Dienste weiter. Nach außen ist damit nur ein Port nötig (`HTTP_PORT`, Standard 8080).

## Sprachen {#sprachen}

Oberfläche, Backend-Texte und MCP-Antworten sind übersetzbar. Die Oberfläche wählt die Sprache je Browser, alles ohne
Browser (Benachrichtigungen, Berichte, MQTT, MCP) folgt der Systemsprache.
