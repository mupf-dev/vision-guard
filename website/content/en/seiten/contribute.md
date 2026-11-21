title: Contribute
summary: Report bugs, contribute translations, licences of code, models and test videos, report vulnerabilities.
toc: ja
de: mitmachen
---
## Contribute {#contribute}

Please report bugs and ideas as an [issue](https://github.com/mupf-dev/vision-guard/issues) in the repository. Notes
for developers and AI agents are in `AGENTS.md`, the interfaces between the services in `CONTRACT.md` (both in
German). Interfaces are changed only through `CONTRACT.md`; all affected services are then updated.

## Translate {#translate}

Adding a language needs no code changes beyond registering it:

1. Copy `frontend/src/i18n/locales/en`, `backend/app/locales/en` and `mcp/locales/en.json` and translate them.
2. Add the language to `frontend/src/i18n/locales/index.ts`.

Missing strings fall back to English.

## License {#license}

VisionGuard is free software under the
[GNU Affero General Public License v3.0](https://github.com/mupf-dev/vision-guard/blob/main/LICENSE). If you run a
modified version as a network service, you must offer its source code to its users.

Model weights and test videos are not part of this licence and keep their own:

| Component | Licence |
|---|---|
| Ultralytics YOLO11 | AGPL-3.0 |
| InsightFace weights `buffalo_l` | **non-commercial** use only |
| Test videos (Intel IoT DevKit sample-videos) | CC BY 4.0 |

The texts of this website are licensed under CC BY 4.0.

## Report a vulnerability {#security}

Please do not open a public issue; use the repository's private reporting (security advisories).
