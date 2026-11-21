title: Features
summary: What VisionGuard does – live detection, identities, items, rules, push and emergencies, virtual sensors, time machine, PTZ, TV, MQTT, languages.
toc: ja
de: funktionen
---
VisionGuard is self-hosted, Docker-based video analytics for network cameras. Camera streams are **not recorded
continuously** but analysed live by AI: objects, people, animals and vehicles are detected, tracked and – optionally –
identified. Rules decide what happens: snapshot, video clip from the RAM ring buffer, push notification to your phone,
MQTT message or webhook.

## Live view and detection {#erkennung}

- **Tile view** with 1–16 cameras, bounding-box overlays, zones and a live event feed
- **Object detection** with YOLO11 on an NVIDIA GPU, batched across all cameras, ByteTrack tracking
- **Events** with filters, snapshots, clips and statistics
- **Camera health:** covered, blurred, too dark, frozen or moved – with notification

## Identities {#identitaeten}

- **Faces** (InsightFace), **licence plates** (fast-alpr) and **pets** (DINOv2 embeddings)
- Unknown subjects automatically get an ID (“Person #12”) and can be named or merged later.
- Faces are collected per track and rated by quality (size, head pose, sharpness); for cameras above 1920 px they are
  cropped from the full resolution.
- Multi-select to merge or delete, with history and undo.
- A **nightly run** bundles fragments, curates the image gallery and adapts per-person thresholds. By default it is a
  dry run with preview; changes apply only after approval in the settings.
- **Presence:** who is where right now, across cameras even without a face (re-identification, kept in memory only).

## Items {#gegenstaende}

- Open vocabulary with YOLOE: 50 everyday objects, extendable
- Location hints (“probably on the table”), changes since yesterday
- Your own specific items (“my key ring”); search also works in German

## Rules and actions {#regeln}

A rule reads like a sentence: *When an unknown person enters zone Gate → snapshot, clip, MQTT.*

| Building block | Options |
|---|---|
| Where | camera, zone |
| What | object class, confidence, identity (known, unknown, specific) |
| When | enter, leave, dwell, posture, gesture, time, sensor; schedule and cooldown |
| Conditions | item missing, weather, sensor state |
| Actions | snapshot, clip, MQTT, webhook, push, pan camera, show on TV |

## Notifications and emergencies {#push}

- **Push** to ntfy or Pushover, with image and answer links
- **Emergencies** such as a fall (“lying on the floor”) are repeated until someone acknowledges them.
- **Please confirm:** for uncertain detections VisionGuard asks – in the UI, via push or through an AI agent – and
  learns from the answer.
- **Posture, falls and gestures** (pose model): “lying on the floor” as a trigger, hand signals as switches
- **Daily report** from a template, optionally written by a language model via an OpenAI-compatible endpoint – via
  push, MQTT, webhook or e-mail

## Virtual sensors and supplies {#sensoren}

Image regions become switches: light on/off by brightness, blinking, reference images, counted items, fill level or a
question to the vision model (yes/no, count up to 3, “empty”). Sensors work as rule trigger and condition and are
available via MQTT and MCP. Low supplies are added to the shopping list automatically.

## Pets {#haustiere}

A **pet diary** counts visits to food, water and litter box per zone and compares them with the usual range.

## Time machine and “Ask the camera” {#zeitmaschine}

- **Time machine:** per camera an optional image memory (image embeddings and a 256 px preview, no video). Searching
  in your own words (“red box in the hallway”) returns time ranges with a filmstrip – also via MCP.
- **Ask the camera:** questions about the current image are answered by a local vision model (Moondream, service
  `vlm`, optional).

## Pan/tilt cameras and TV {#ptz}

- **PTZ via ONVIF:** control pad in the live view, save positions and the home position right there, scheduled
  patrols, following people and animals, rule action “pan camera”. Zones, items and sensors apply to the home position
  and pause while the camera looks elsewhere.
- **Live view on your TV (DLNA):** rule action “show on TV” – for example person at the door → camera full screen for
  60 seconds, then back to the programme. Tested with Samsung (Tizen).

## Integration {#anbindung}

- **MQTT** to the outside (e.g. Home Assistant): all events, counters per camera and object class, sensors. Read-only
  from outside, via a separate listener.
- **REST API** and **webhooks**, API keys with `read` and `write` scopes
- **MCP server** for AI agents – see [AI agents](ai-agents.html)
- **YouTube live streams** as a camera source (public city or traffic webcams); the stream is analysed live, not
  stored.

## Administration {#verwaltung}

Cameras with connection test, zone editor, rule editor, settings (retention, recognition thresholds, nightly run, push
targets, TV, MQTT), system status with GPU load and models.

## Languages {#sprachen}

- The interface is available in **English** (default) and **German**. The language is chosen per browser (globe icon
  in the header) and otherwise follows the browser language.
- The **system language** applies to everything created without a browser: notifications, daily report, questions,
  MQTT texts and MCP answers.
- A new language needs only translation files – see [Contribute](contribute.html#translate).
