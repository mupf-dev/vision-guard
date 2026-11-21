title: Mitmachen
summary: Fehler melden, Übersetzungen beitragen, Lizenzen von Code, Modellen und Testvideos, Sicherheitslücken melden.
toc: ja
---
## Mitmachen {#mitmachen}

Fehler und Vorschläge bitte als [Issue](https://github.com/mupf-dev/vision-guard/issues) im Repository. Hinweise für
Entwicklerinnen, Entwickler und KI-Agenten stehen in `AGENTS.md`, die Schnittstellen zwischen den Diensten in
`CONTRACT.md` (beide auf Deutsch). Schnittstellen werden nur über `CONTRACT.md` geändert, danach werden alle
betroffenen Dienste angepasst.

## Übersetzen {#uebersetzen}

Eine neue Sprache braucht keine Codeänderung außer ihrer Registrierung:

1. `frontend/src/i18n/locales/en`, `backend/app/locales/en` und `mcp/locales/en.json` kopieren und übersetzen.
2. Die Sprache in `frontend/src/i18n/locales/index.ts` eintragen.

Fehlende Texte fallen auf Englisch zurück.

## Lizenz {#lizenz}

VisionGuard ist freie Software unter der
[GNU Affero General Public License v3.0](https://github.com/mupf-dev/vision-guard/blob/main/LICENSE). Wer eine
veränderte Fassung als Netzwerkdienst betreibt, muss den Nutzern den Quellcode anbieten.

Modellgewichte und Testvideos gehören nicht zu dieser Lizenz und behalten ihre eigenen:

| Bestandteil | Lizenz |
|---|---|
| Ultralytics YOLO11 | AGPL-3.0 |
| InsightFace-Gewichte `buffalo_l` | nur **nicht kommerzielle** Nutzung |
| Testvideos (Intel IoT DevKit sample-videos) | CC BY 4.0 |

Die Texte dieser Website stehen unter CC BY 4.0.

## Sicherheitslücke melden {#sicherheit}

Bitte nicht öffentlich als Issue, sondern über die private Meldefunktion des Repositorys (Security Advisories).
