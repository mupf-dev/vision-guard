title: AI agents
summary: VisionGuard as an MCP server – setup with an API key, the 23 tools and notes on access from outside.
toc: ja
de: ki-agenten
---
The `mcp` service exposes VisionGuard as a [Model Context Protocol](https://modelcontextprotocol.io) server
(Streamable HTTP). AI assistants can then answer questions like “Where is my remote?”, “What changed since this
morning?” or “Is someone at the door?”.

## Setup {#einrichten}

- **URL:** `http://<host>:8080/mcp` (via nginx; internally `http://mcp:8100/mcp`)
- **API key:** create one under *Administration → API access*. Scope `read` is enough for all reading tools; tools
  with side effects (marked ✎ below) need `write`. The key is shown only once and can be revoked there at any time.
  Without a valid key `/mcp` answers 401.

Example for Claude Code:

```sh
claude mcp add --transport http visionguard http://localhost:8080/mcp \
  --header "Authorization: Bearer $VG_API_KEY"
```

Example for clients with a JSON configuration (`mcpServers`):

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

Self-test in the container: `docker compose exec -e VG_API_KEY=vgt_… mcp python selftest.py` checks the 401 without a
key and that all tools are offered, and calls `list_cameras`, `find_object`, `who_is_where`, `what_changed` and
`search_history`, among others.

## Tools {#werkzeuge}

| Tool | Purpose |
|---|---|
| `find_object(query)` | find an item: “remote: currently visible in the living room, probably on the table, since 14:02” |
| `list_visible_objects(…)` | all currently visible items, per camera or room |
| `get_object_history(item_id)` | history of an item |
| `list_cameras()` | cameras with room and state |
| `get_camera_snapshot(…)` | current camera image (JPEG, max. 1600 px wide) |
| `who_is_where()` | which people and animals are visible where right now |
| `search_history(query, …)` | time machine: “Tue 14:03–14:21 in the hallway, 71 % match” with a signed preview |
| `what_changed(since?, until?, …)` | what has appeared, disappeared or moved since … |
| `list_notifications(…)` | latest notifications |
| `get_camera_health(…)` | image health of the cameras (covered, dark, …) |
| `list_alerts(…)` / `acknowledge_alert(event_id)` ✎ | show / acknowledge emergencies |
| `list_open_questions()` / `answer_question(id, answer)` ✎ | “please confirm” questions |
| `get_pet_diary(pet?, days?)` | pet diary |
| `get_daily_report(date?)` | stored daily report or a preview (the preview never uses a language model) |
| `get_nightly_report(report_id?)` | report of the nightly face run (read-only) |
| `ask_camera(question, …)` | ask about the current image (local vision model; at most 12 questions per hour via API keys) |
| `list_sensors(…)` / `get_sensor(…)` | virtual sensors and supplies |
| `get_shopping_list()` / `add_to_shopping_list(name)` ✎ | shopping list |
| `ptz_status(…)` / `ptz_move_to(preset, …)` ✎ | pan/tilt cameras: orientation and positions / move to a position |
| `show_on_tv(…)` ✎ | show a camera's live image on the TV |

Answers follow the system language (English or German).

## Access from outside {#zugriff}

- Do **not expose port 8080 directly** to the internet; put a reverse proxy with TLS (e.g. Caddy, Traefik, nginx with
  Let's Encrypt) or a tunnel (e.g. Cloudflare Tunnel) in front of it.
- Set `MCP_ALLOWED_HOSTS` to the public host name and enter `public_base_url` in the settings so that image links in
  answers are absolute.
- Use API keys over HTTPS only, create separate keys with scope `read` for agents and revoke keys you no longer need.
- Even a key with `write` can neither change nor see push targets, the language model address, the location, report
  delivery or `public_base_url` – that requires a browser login.

> Camera images and item crops are sent to the provider of the AI model your agent uses. To avoid that, use a local
> model.
