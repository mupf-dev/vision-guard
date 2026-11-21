#!/bin/sh
# SPDX-FileCopyrightText: 2026 VisionGuard contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
# Baut die Seite und prüft Ausgabe + Quellen auf verbotene Muster. Exit 1 bei Funden.
set -eu
cd "$(dirname "$0")"
python3 build.py
# Ausgabe, Quellen und Generator prüfen (die Prüfskripte check-leaks.py und kit/leakcheck.py enthalten die Muster und bleiben außen vor)
exec python3 check-leaks.py docs content tools static build.py check-leaks.sh README.md sitekit.json kit/sitekit.py kit/style.css kit/site.js kit/theme.css kit/README.md "$@"
