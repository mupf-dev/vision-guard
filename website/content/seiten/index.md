title: Start
summary: VisionGuard – selbst gehostete KI-Videoanalyse für Netzwerkkameras. Erkennung, Gesichter, Kennzeichen, Haustiere, Gegenstände, Regeln, Push, MQTT und ein MCP-Server für KI-Agenten – live auf der eigenen GPU, ohne Daueraufzeichnung.
hero: ja
---
::: html
<section class="hero" aria-labelledby="hero-titel">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Open Source · AGPL-3.0 · selbst gehostet</p>
      <h1 id="hero-titel">KI-Videoanalyse für deine Kameras.<br><span class="hl">Auf deiner eigenen Hardware.</span></h1>
      <p class="lead"><strong>VisionGuard</strong> wertet die Streams von Netzwerkkameras live auf der GPU aus: Personen, Tiere und Fahrzeuge erkennen und verfolgen, Gesichter, Kennzeichen und Haustiere wiedererkennen, sich merken, wo Dinge liegen – und mit Regeln, Push-Nachrichten, MQTT oder einem MCP-Server für KI-Agenten reagieren. Keine Daueraufzeichnung, keine Cloud nötig.</p>
      <div class="buttons">
        <a class="btn primary" href="schnellstart.html">Schnellstart</a>
        <a class="btn" href="funktionen.html">Was VisionGuard kann</a>
        <a class="btn" href="https://github.com/mupf-dev/vision-guard" rel="noopener">Quellcode</a>
      </div>
      <ol class="flow" aria-label="Weg eines Kamerabilds in Kurzform">
        <li><b>Kamera</b></li><li>go2rtc</li><li>GPU-Worker</li><li>Regeln</li><li><b>Push · MQTT · MCP</b></li>
      </ol>
    </div>
    <div class="hero-art">
      <a href="assets/img/live.webp"><img src="assets/img/live-sm.webp" width="720" height="450" decoding="async" style="display:block;width:100%;height:auto;border-radius:10px;border:1px solid var(--h-line)" alt="Live-Ansicht von VisionGuard mit Kamerakacheln, Erkennungsrahmen, Zonen und einem Live-Ereignisstrom"></a>
      <p class="note" style="margin-top:.6rem">Live-Ansicht mit Demodaten (keine echten Personen).</p>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Eckdaten">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M7 20h10"/></svg></span><div><b>16 Kameras</b><span>auf einer GPU, je 5 Bilder/s</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 20V14M9.3 20V10M14.6 20V7M20 20V3"/></svg></span><div><b>20–35 % GPU</b><span>gemessen auf einer RTX 4080 Laptop-GPU, 1,9 GB Grafikspeicher</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/></svg></span><div><b>Nur Clips</b><span>keine Daueraufzeichnung – Clips aus dem RAM-Ringpuffer, wenn eine Regel auslöst</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/></svg></span><div><b>1 Befehl</b><span><code>docker compose up</code> startet den ganzen Stack</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="funktionen-kurz">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Funktionen</p>
      <h2 id="funktionen-kurz">Alles passiert lokal.</h2>
      <p>Restreaming, GPU-Worker, Backend, Datenbank, MQTT-Broker und Weboberfläche laufen in Docker auf deinem Rechner. Kameras werden nur einmal angezapft, Bilder verlassen dein Netz nur, wenn du es ausdrücklich einstellst.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M7 20h10"/><path d="M8 9h3v4H8z"/></svg></span><h3>Live-Erkennung</h3><p>YOLO11 auf der GPU, gebündelt über alle Kameras, Tracking mit ByteTrack, Zonen und Overlays im Browser per WebRTC.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg></span><h3>Gesichter, Kennzeichen, Haustiere</h3><p>InsightFace, fast-alpr und DINOv2. Unbekannte bekommen eine Nummer, lassen sich benennen und zusammenführen; ein Nachtlauf räumt Bruchstücke auf.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8"/></svg></span><h3>„Wo ist die Fernbedienung?“</h3><p>Gegenstände mit offenem Vokabular (YOLOE), Ortsangaben wie „wahrscheinlich auf dem Tisch“ und ein tägliches Änderungsprotokoll.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h10M4 18h6"/><circle cx="18" cy="16" r="3"/></svg></span><h3>Regeln und Aktionen</h3><p>Zone, Klasse, Identität, Haltung, Geste, Zeit oder Sensor als Auslöser → Schnappschuss, Clip, Push, MQTT, Webhook, PTZ oder Fernseher.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/></svg></span><h3>Push und Notfälle</h3><p>ntfy oder Pushover mit Bild, Sturzerkennung mit Wiederholung bis zur Bestätigung, Rückfragen („Bitte bestätigen“), aus denen das System lernt.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><h3>Zeitmaschine</h3><p>Ein durchsuchbares Bildgedächtnis (SigLIP 2 und pgvector, kein Video): „roter Karton im Flur“ liefert die passenden Zeiträume.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></span><h3>Die Kamera fragen</h3><p>Ein lokales Vision-Modell beantwortet Fragen zum aktuellen Bild und speist virtuelle Sensoren wie „Ist das Fenster offen?“.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="2" y="7" width="20" height="13" rx="2"/><path d="m17 2-5 5-5-5"/></svg></span><h3>Home Assistant und MQTT</h3><p>Ereignisse, Zähler je Kamera, Sensoren und Hinweise per MQTT (von außen nur lesend), dazu Webhooks und eine REST-API mit Schlüsseln.</p></li>
    </ul>
    <p class="note">Ausführlich: <a href="funktionen.html">Funktionsumfang</a> · <a href="oberflaeche.html">Die Oberfläche</a> · <a href="doku/index.html">Dokumentation</a>.</p>
  </div>
</section>

<section class="section alt" aria-labelledby="agenten-kurz">
  <div class="wrap split">
    <div>
      <p class="eyebrow">KI-Agenten</p>
      <h2 id="agenten-kurz" class="h2-plain">Frag deinen Assistenten: „Wo sind meine Schlüssel?“</h2>
      <p class="muted-lead">Der Dienst <code>mcp</code> stellt VisionGuard als Model-Context-Protocol-Server bereit. KI-Agenten finden Gegenstände, sehen nach, was sich seit heute Morgen geändert hat, holen ein Kamerabild oder fragen, ob jemand an der Tür steht.</p>
      <ul class="checks">
        <li><strong>23 Werkzeuge</strong> – von <code>find_object</code> über <code>what_changed</code> bis <code>show_on_tv</code></li>
        <li><strong>API-Schlüssel</strong> mit den Rechten <code>read</code> und <code>write</code>, jederzeit widerrufbar</li>
        <li><strong>Medien</strong> nur als signierte, ablaufende Links</li>
      </ul>
      <p class="note">Einrichtung und Werkzeugliste: <a href="ki-agenten.html">KI-Agenten</a>.</p>
    </div>
    <figure class="shot">
      <a href="assets/img/gegenstaende.webp"><img src="assets/img/gegenstaende-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Gegenstandsliste von VisionGuard: je Raum sichtbare Dinge mit vermutetem Ort und Zeitpunkt der letzten Sichtung"></a>
      <figcaption>Gegenstände je Raum – dieselben Daten, die ein KI-Agent über <code>find_object</code> abfragt.</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="ablauf">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">So läuft es</p>
      <h2 id="ablauf">Vom Kamerabild zur Benachrichtigung.</h2>
      <p>Jede Kamera wird nur einmal verbunden. go2rtc verteilt den Stream an den Browser und an den GPU-Worker, der Worker meldet Erkennungen per MQTT an das Backend, das Regeln auswertet und Aktionen ausführt.</p>
    </div>
    <ol class="steps">
      <li><h3>Empfangen</h3><p>go2rtc holt den Haupt- und den Substream der Kamera und reicht sie per WebRTC an den Browser und per RTSP an den Worker weiter.</p></li>
      <li><h3>Erkennen</h3><p>Der Worker erkennt und verfolgt Objekte, bestimmt Gesichter, Kennzeichen, Tiere, Gegenstände und Haltungen und hält die letzten Sekunden im RAM.</p></li>
      <li><h3>Entscheiden</h3><p>Das Backend speichert Ereignisse, ordnet Identitäten zu und prüft die Regeln mit Zone, Zeitplan, Bedingungen und Abklingzeit.</p></li>
      <li><h3>Reagieren</h3><p>Schnappschuss, Clip aus dem Ringpuffer, Push, MQTT, Webhook, Kameraschwenk oder Bild auf dem Fernseher – und alles abrufbar per REST oder MCP.</p></li>
    </ol>
    <p class="note">Details: <a href="doku/architektur.html">Architektur</a> · <a href="doku/konfiguration.html">Konfiguration</a>.</p>
  </div>
</section>

<section class="section cta" aria-labelledby="start-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Ausprobieren</p>
      <h2 id="start-cta">Mit Demokameras in wenigen Minuten.</h2>
      <p>Repository klonen, <code>.env</code> anlegen, Demovideos laden und <code>docker compose up</code> – das Demoprofil startet zwei simulierte Kameras und zwei Beispielregeln.</p>
      <div class="buttons">
        <a class="btn primary" href="schnellstart.html">Schnellstart</a>
        <a class="btn" href="https://github.com/mupf-dev/vision-guard" rel="noopener">Repository auf GitHub</a>
        <a class="btn" href="mitmachen.html">Mitmachen</a>
      </div>
    </div>
    <div class="status">
      <p><span class="tag">Voraussetzungen</span></p>
      <p>Docker mit Compose v2 und eine NVIDIA-GPU mit dem NVIDIA Container Toolkit (Treiber ab 550, CUDA 12.4). Rund 15 GB für Images und 400 MB für Modelle.</p>
      <p><a href="sicherheit.html">Datenschutz &amp; Sicherheit</a></p>
    </div>
  </div>
</section>
:::
