title: KI-Agenten
summary: VisionGuard als MCP-Server – Einrichtung mit API-Schlüssel, die 23 Werkzeuge und Hinweise zum Zugriff von außen.
toc: ja
---
Der Dienst `mcp` stellt VisionGuard als [Model-Context-Protocol](https://modelcontextprotocol.io)-Server bereit
(Streamable HTTP). KI-Assistenten beantworten damit Fragen wie „Wo ist meine Fernbedienung?“, „Was hat sich seit heute
Morgen geändert?“ oder „Steht jemand an der Tür?“.

## Einrichten {#einrichten}

- **Adresse:** `http://<host>:8080/mcp` (über nginx; intern `http://mcp:8100/mcp`)
- **API-Schlüssel:** unter *Verwaltung → API-Zugänge* anlegen. Das Recht `read` genügt für alle lesenden Werkzeuge;
  Werkzeuge mit Wirkung (unten mit ✎ markiert) brauchen `write`. Der Schlüssel wird nur einmal angezeigt und lässt sich
  dort jederzeit widerrufen. Ohne gültigen Schlüssel antwortet `/mcp` mit 401.

Beispiel für Claude Code:

```sh
claude mcp add --transport http visionguard http://localhost:8080/mcp \
  --header "Authorization: Bearer $VG_API_KEY"
```

Beispiel für Clients mit JSON-Konfiguration (`mcpServers`):

```json
{
  "mcpServers": {
    "visionguard": {
      "type": "http",
      "url": "https://vg.example.org/mcp",
      "headers": { "Authorization": "Bearer vgt_…" }
    }
  }
}
```

Selbsttest im Container: `docker compose exec -e VG_API_KEY=vgt_… mcp python selftest.py` prüft die Antwort 401 ohne
Schlüssel, ob alle Werkzeuge angeboten werden, und ruft unter anderem `list_cameras`, `find_object`, `who_is_where`,
`what_changed` und `search_history` auf.

## Werkzeuge {#werkzeuge}

| Werkzeug | Zweck |
|---|---|
| `find_object(query)` | Gegenstand finden: „Fernbedienung: gerade sichtbar im Wohnzimmer, wahrscheinlich auf dem Tisch, seit 14:02“ |
| `list_visible_objects(…)` | alle gerade sichtbaren Gegenstände, je Kamera oder Raum |
| `get_object_history(item_id)` | Verlauf eines Gegenstands |
| `list_cameras()` | Kameras mit Raum und Zustand |
| `get_camera_snapshot(…)` | aktuelles Kamerabild (JPEG, höchstens 1600 px breit) |
| `who_is_where()` | welche Personen und Tiere gerade wo zu sehen sind |
| `search_history(query, …)` | Zeitmaschine: „Di 14:03–14:21 im Flur, 71 % Übereinstimmung“ mit signierter Vorschau |
| `what_changed(since?, until?, …)` | was seit … aufgetaucht, verschwunden oder umgestellt wurde |
| `list_notifications(…)` | letzte Benachrichtigungen |
| `get_camera_health(…)` | Bildzustand der Kameras (verdeckt, dunkel …) |
| `list_alerts(…)` / `acknowledge_alert(event_id)` ✎ | Notfälle anzeigen / bestätigen |
| `list_open_questions()` / `answer_question(id, answer)` ✎ | Rückfragen „Bitte bestätigen“ |
| `get_pet_diary(pet?, days?)` | Tiertagebuch |
| `get_daily_report(date?)` | gespeicherter Tagesbericht oder Vorschau (die Vorschau nutzt nie ein Sprachmodell) |
| `get_nightly_report(report_id?)` | Bericht des nächtlichen Gesichterlaufs (nur lesend) |
| `ask_camera(question, …)` | Frage zum aktuellen Bild (lokales Vision-Modell; höchstens 12 Fragen pro Stunde über API-Schlüssel) |
| `list_sensors(…)` / `get_sensor(…)` | virtuelle Sensoren und Vorräte |
| `get_shopping_list()` / `add_to_shopping_list(name)` ✎ | Einkaufsliste |
| `ptz_status(…)` / `ptz_move_to(preset, …)` ✎ | Schwenkkameras: Ausrichtung und Positionen / Position anfahren |
| `show_on_tv(…)` ✎ | Live-Bild einer Kamera auf dem Fernseher zeigen |

Die Antworten folgen der Systemsprache (Englisch oder Deutsch).

## Zugriff von außen {#zugriff}

- Port 8080 **nicht direkt ins Internet** stellen, sondern einen Reverse-Proxy mit TLS (z. B. Caddy, Traefik, nginx
  mit Let's Encrypt) oder einen Tunnel (z. B. Cloudflare Tunnel) davorsetzen.
- `MCP_ALLOWED_HOSTS` auf den öffentlichen Hostnamen setzen und in den Einstellungen `public_base_url` eintragen,
  damit Bildlinks in Antworten absolut sind.
- API-Schlüssel nur über HTTPS verwenden, für Agenten eigene Schlüssel mit `read` anlegen und nicht mehr benötigte
  widerrufen.
- Auch ein Schlüssel mit `write` kann Push-Ziele, die Adresse des Sprachmodells, den Standort, den Berichtsversand und
  `public_base_url` weder ändern noch sehen – das geht nur nach Anmeldung im Browser.

> Kamerabilder und Ausschnitte von Gegenständen gehen an den Anbieter des KI-Modells, das dein Agent verwendet.
> Wer das vermeiden will, nutzt ein lokales Modell.
