title: Architecture
summary: VisionGuard's services and how they work together – go2rtc, GPU worker, backend, MQTT, database, vision model and MCP server.
group: konzept
order: 10
quelle: README and CONTRACT.md in the repository
de: architektur
---
VisionGuard consists of several Docker services started by a single `docker-compose.yml`. All interfaces between the
services – MQTT topics, REST endpoints, data formats – are described in a binding contract (`CONTRACT.md`). Changes
always go through this contract; all affected services are then updated.

## Overview {#ueberblick}

```text
 Cameras (RTSP) ──▶ go2rtc ──WebRTC/MSE──▶ Browser (React UI, nginx)
                      │                         ▲  REST + WebSocket
                      │ RTSP (sub stream)       │
                      ▼                         │
                 worker (GPU) ──MQTT──▶ mosquitto ◀──▶ backend (FastAPI) ──▶ PostgreSQL (pgvector)
                 YOLO11, ByteTrack,        ▲           rules, events,        media volume
                 face/plate/pet,           │ GPU lease identities, items,    (snapshots/clips)
                 YOLOE items, pose,        │           notifications, auth
                 RAM ring buffer for clips │                ▲
                                     vlm (vision model)     │ REST
                                                        mcp (AI agents, /mcp)
```

## Services {#dienste}

| Service | Technology | Role |
|---|---|---|
| `frontend` | React 19, TypeScript, Vite, nginx | user interface and reverse proxy for all other services |
| `backend` | Python 3.12, FastAPI, SQLAlchemy, paho-mqtt | rules, events, identities, items, notifications, authentication |
| `worker` | PyTorch 2.5 / CUDA 12.4, Ultralytics YOLO11, supervision, InsightFace, fast-alpr, timm | detection, tracking, identification, ring buffer for clips |
| `mcp` | MCP server (Streamable HTTP) | access for AI agents at `/mcp` |
| `vlm` | local vision model | “Ask the camera” and image sensors; borrows the GPU from the worker (Compose profile `vlm`) |
| `go2rtc` | go2rtc | restreaming – one connection per camera |
| `mosquitto` | MQTT broker | internal 1883 with full access, separate read-only listener for the outside |
| `db` | PostgreSQL 17 with pgvector | data, embeddings for identities and the time machine |
| `testcam` | simulated RTSP cameras | demo data (Compose profile `demo`) |

## Image path {#bildweg}

1. **One connection per camera.** go2rtc pulls the main and optionally the sub stream. The browser receives the image
   via WebRTC or MSE, the worker via RTSP – the camera itself sees only one client.
2. **Batched detection.** The worker collects frames from all cameras and runs them through YOLO11 in batches.
   ByteTrack links detections into tracks. Per track, face, plate and pet recognition run as needed, along with the
   pose model and open-vocabulary item detection.
3. **Ring buffer instead of recording.** The last seconds of every camera are held in a RAM buffer (tmpfs, size
   `BUFFER_SIZE`). A file is written only when a rule asks for a clip.
4. **Events via MQTT.** The worker reports tracks, detections and states to the broker; the backend subscribes,
   stores events and evaluates the rules.
5. **Actions.** The backend creates snapshots and clips, sends push notifications, publishes MQTT messages, calls
   webhooks, pans cameras or shows an image on the TV.

## GPU lease {#gpu}

The worker and the vision model share one GPU. When someone asks the camera or an image sensor takes a reading, the
`vlm` service briefly borrows the GPU from the worker. This keeps detection smooth even on a single graphics card.

## Interface and proxy {#oberflaeche}

nginx in the `frontend` service serves the React interface and forwards `/api`, the WebSocket, the go2rtc streams and
`/mcp` to the respective services. Only one port is needed from the outside (`HTTP_PORT`, default 8080).

## Languages {#sprachen}

The interface, backend texts and MCP answers are translatable. The interface picks the language per browser;
everything without a browser (notifications, reports, MQTT, MCP) follows the system language.
