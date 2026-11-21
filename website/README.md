# VisionGuard – Projekt-Website

Quellen und Generator der öffentlichen Website von **VisionGuard**: <https://mupf-dev.github.io/vision-guard/>.

Zweisprachig: **Deutsch** an der Wurzel, **Englisch** unter `en/`. Gestaltung, Generator und Prüfskript
kommen aus dem gemeinsamen Design-Kern **site-kit** (Ordner `kit/`, nicht hier bearbeiten).

Die Website liegt in einem Unterordner, weil `docs/` im Wurzelverzeichnis des Repositorys die Projektdokumente
enthält. Ausgeliefert wird `website/docs/` über den Workflow `.github/workflows/pages.yml` (Pages-Quelle: GitHub Actions).

## Aufbau

| Pfad | Inhalt |
|---|---|
| `content/seiten/*.md`, `content/en/seiten/*.md` | Hauptseiten DE/EN; englische Seiten nennen ihr deutsches Gegenstück mit `de: <slug>` |
| `content/doku/*.md`, `content/en/doku/*.md` | Dokumentationsseiten (Regeln: `tools/INHALTSREGELN.md`) |
| `tools/galerie.py` | erzeugt die Seiten „Oberfläche“/„Interface“ aus der Bildliste (nicht von Hand bearbeiten) |
| `static/` | Icon und Bilder – werden nach `docs/assets/` kopiert |
| `build.py` | Angaben der Website (Name, Navigation, Texte, Logo, Umbruchstellen der Kopfzeile) |
| `check-leaks.py`, `check-leaks.sh` | Prüfung auf verbotene Inhalte (Muster dieser Website + Kern) |
| `sitekit.json` | Name des Akzent-Themes in site-kit |
| `kit/` | Kopie des Design-Kerns aus site-kit (Generator, Stylesheet, Skript, Theme) |
| `docs/` | **generierte** Website (eingecheckt, vom Workflow veröffentlicht) |

## Bauen und prüfen

```sh
cd website
python3 tools/galerie.py               # nur nach Änderungen an Screenshots
./check-leaks.sh                       # baut nach docs/ und prüft; Exit 1 bei Funden
python3 -m http.server -d docs 8000    # lokal ansehen: http://localhost:8000/
```

## Design-Kern aktualisieren

```sh
python3 ../../site-kit/sync.py .       # kit/ auf den Stand von site-kit bringen
./check-leaks.sh                       # neu bauen und prüfen, dann kit/ und docs/ zusammen committen
```
