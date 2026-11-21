title: Quickstart
summary: Start VisionGuard with Docker Compose – requirements, demo with simulated cameras, your own cameras and YouTube live streams.
toc: ja
de: schnellstart
---
## Requirements {#voraussetzungen}

- Docker with Compose v2
- NVIDIA GPU with the [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/);
  `docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi` must work.
  The worker image uses **CUDA 12.4**, the driver must be version 550 or later.
- About 15 GB of disk space for images and about 400 MB for models (downloaded into the `models` volume on first
  start)

## Start {#starten}

```sh
git clone https://github.com/mupf-dev/vision-guard.git
cd vision-guard
cp .env.example .env              # set admin password and SECRET_KEY: SECRET_KEY=$(openssl rand -hex 32)
./testcam/download-videos.sh      # only needed for the demo cameras
docker compose up -d --build
```

The interface runs at **http://localhost:8080** (login from `.env`, default `admin` / `admin`).

On first start the backend creates two demo cameras and two example rules (`DEMO_CAMERAS=1`). Without the demo: set
`DEMO_CAMERAS=0` and `COMPOSE_PROFILES=` in `.env`. With `COMPOSE_PROFILES=demo,vlm` the vision model for “Ask the
camera” and image sensors starts as well.

## Adding your own camera {#kamera}

*Administration → Cameras → Add camera:*

- **URL:** main stream for live view, snapshots and clips, e.g. for Reolink
  `rtsp://user:pass@192.0.2.10:554/h264Preview_01_main`
- **Detect URL** (recommended): low-resolution sub stream for the AI, e.g. `…/h264Preview_01_sub`. This saves a lot
  of CPU for decoding when you run many cameras.

## YouTube live streams {#youtube}

A YouTube live link can be used as camera URL as well, for example public city or traffic webcams. The backend only
resolves the current stream address with `yt-dlp`; the video is analysed live and **not stored**. For public webcams,
switch off face and licence plate recognition (GDPR).

## Performance {#leistung}

Measured on an RTX 4080 Laptop GPU: 16 cameras × 5 frames/s, i.e. 80 frames/s in total, at 20–35 % GPU load,
1.9 GB of video memory and about 4.3 GB of RAM. With high-resolution cameras, CPU decoding becomes the bottleneck –
use a sub stream as detect URL.

## Next {#weiter}

- All settings in `.env`: [Configuration](docs/configuration.html)
- Structure and services: [Architecture](docs/architecture.html)
- Connect AI agents: [AI agents](ai-agents.html)
