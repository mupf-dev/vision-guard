title: Privacy & security
summary: Privacy by design in VisionGuard – local processing, biometric data, credentials, API keys and media links.
toc: ja
de: sicherheit
---
VisionGuard processes images from homes, houses and properties. It is therefore built to store as little as possible
and to send nothing out of your network unless you ask it to.

## Runs on your hardware {#lokal}

- All services run in Docker on your machine. Cloud models must be **explicitly enabled** per camera; by default
  nothing leaves your network.
- **No continuous recording:** clips are created only from a RAM ring buffer when a rule fires.
- The time machine stores only image embeddings and small previews, no video – and only for cameras where it is
  enabled.

## Biometric data {#biometrie}

- Face recognition processes **biometric data** (GDPR Art. 9). Identification can be switched off per camera;
  retention periods are under *Administration → Settings*.
- **Re-identification across cameras** (presence without a face) is kept in memory only and expires automatically.
- For public webcams (e.g. YouTube live streams), switch off face and licence plate recognition for that camera.

## Credentials and keys {#zugang}

- **Camera credentials stay in the backend:** masked in the API, never passed to the worker, never logged.
- **Media** (snapshots, clips, previews) goes out only as **signed, expiring links**.
- **API keys** have `read` or `write` scope, are shown only once and can be revoked.
- Settings with outside effect (push targets, language model, location, report delivery, public address) can only be
  changed after a browser login, not with an API key.
- **Login** is rate-limited (at most 5 failed attempts per minute and IP). With a weak password, login is only
  possible from private networks. `SECRET_KEY` must be at least 32 characters, otherwise the backend does not start.
- The API documentation at `/api/docs` requires a login or API key by default.

## MQTT {#mqtt}

The broker has two entry points: inside the Docker network with full access, and a separate external port that is
**read-only**. Home Assistant and other systems see events, counters and sensors but cannot trigger anything.

## Running on the internet {#internet}

Do not expose port 8080 directly. Put a reverse proxy with TLS or a tunnel in front of it – details under
[AI agents › Access from outside](ai-agents.html#zugriff).

## Report a vulnerability {#melden}

Please do not open a public issue; use the repository's private reporting – see
[Contribute](contribute.html#security).
