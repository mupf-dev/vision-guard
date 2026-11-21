title: Configuration
summary: The settings in .env – ports, login, keys, demo, Compose profiles, MQTT, ring buffer, time zone and MCP hosts.
group: betrieb
order: 20
quelle: README in the repository
de: konfiguration
---
The basic settings live in the `.env` file in the root directory (template: `.env.example`). Everything else –
cameras, zones, rules, retention, push targets, TV – is configured in the interface under *Administration*.

## Variables {#variablen}

| Variable | Default | Meaning |
|---|---|---|
| `HTTP_PORT` | `8080` | port of the user interface |
| `ADMIN_USER` / `ADMIN_PASSWORD` | `admin` / `admin` | login. With a weak password only from private networks; at most 5 failed attempts per minute and IP |
| `SECRET_KEY` | `change-me-please` | signs session cookies, API key hashes and media links. **Required:** at least 32 characters, otherwise the backend does not start |
| `POSTGRES_PASSWORD` | `vg` | database |
| `DEMO_CAMERAS` | `1` | create demo cameras on first start |
| `COMPOSE_PROFILES` | `demo` | starts the `testcam` service; `demo,vlm` also starts the vision model |
| `MQTT_PORT` | `1883` | external MQTT port (anonymous, **read-only**; writing only inside the Docker network) |
| `VG_PUBLIC_DOCS` | `0` | `1` = API docs at `/api/docs` without login |
| `BUFFER_SIZE` | `1g` | RAM (tmpfs) for the clip ring buffer |
| `TZ` | `Europe/Berlin` | time zone for schedules |
| `MCP_ALLOWED_HOSTS` | empty | allowed host names for `/mcp`, comma-separated (e.g. `vg.example.org,localhost`); empty = no check |

More worker variables (models, batch size, hardware decoding with NVDEC) are described in `worker/README.md` in the
repository.

## Running without the demo {#ohne-demo}

```sh
DEMO_CAMERAS=0
COMPOSE_PROFILES=
```

To use the vision model, set `COMPOSE_PROFILES=vlm`. Without this profile, “Ask the camera” and the image sensors are
missing after a restart.

## Sizing the ring buffer {#ringpuffer}

`BUFFER_SIZE` sets how much memory (tmpfs) the worker may reserve for the last seconds of all cameras. Clips are cut
from this buffer when a rule asks for them. Increase the value for many or high-resolution cameras.

## Access from outside {#aussen}

- Do not expose `HTTP_PORT` directly to the internet; put it behind a reverse proxy with TLS or a tunnel.
- Set `MCP_ALLOWED_HOSTS` to the public name and enter `public_base_url` (e.g. `https://vg.example.org`) in the
  settings so that image links in answers are absolute.
- Leave `VG_PUBLIC_DOCS` at `0`.

## Privacy-related settings {#datenschutz}

Under *Administration → Settings* and per camera:

- switch identification (faces, plates) on or off per camera
- separate retention periods for events, media (snapshots and clips), items, time machine, notifications, sensor
  data and camera questions
- switch the time machine on or off per camera
- cloud models must be explicitly enabled per camera

More under [Privacy & security](../security.html).
