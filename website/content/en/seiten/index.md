title: Home
summary: VisionGuard – self-hosted AI video analytics for network cameras. Detection, faces, plates, pets, items, rules, push, MQTT and an MCP server for AI agents – live on your own GPU, without continuous recording.
hero: ja
de: index
---
::: html
<section class="hero" aria-labelledby="hero-titel">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Open source · AGPL-3.0 · self-hosted</p>
      <h1 id="hero-titel">AI video analytics for your cameras.<br><span class="hl">On your own hardware.</span></h1>
      <p class="lead"><strong>VisionGuard</strong> analyses network camera streams live on your GPU: it detects and tracks people, animals and vehicles, recognises faces, licence plates and pets, remembers where your things are – and reacts with rules, push notifications, MQTT or an MCP server for AI agents. No continuous recording, no cloud required.</p>
      <div class="buttons">
        <a class="btn primary" href="quickstart.html">Quickstart</a>
        <a class="btn" href="features.html">What VisionGuard does</a>
        <a class="btn" href="https://github.com/mupf-dev/vision-guard" rel="noopener">Source code</a>
      </div>
      <ol class="flow" aria-label="Path of a camera image in short">
        <li><b>Camera</b></li><li>go2rtc</li><li>GPU worker</li><li>Rules</li><li><b>Push · MQTT · MCP</b></li>
      </ol>
    </div>
    <div class="hero-art">
      <a href="../assets/img/live.webp"><img src="../assets/img/live-sm.webp" width="720" height="450" decoding="async" style="display:block;width:100%;height:auto;border-radius:10px;border:1px solid var(--h-line)" alt="VisionGuard live view with camera tiles, detection boxes, zones and a live event feed"></a>
      <p class="note" style="margin-top:.6rem">Live view with demo data (no real people).</p>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Key figures">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M7 20h10"/></svg></span><div><b>16 cameras</b><span>on one GPU, 5 frames/s each</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 20V14M9.3 20V10M14.6 20V7M20 20V3"/></svg></span><div><b>20–35 % GPU</b><span>measured on an RTX 4080 Laptop GPU, 1.9 GB video memory</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/></svg></span><div><b>Clips only</b><span>no continuous recording – clips from the RAM ring buffer when a rule fires</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/></svg></span><div><b>1 command</b><span><code>docker compose up</code> starts the whole stack</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="funktionen-kurz">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Features</p>
      <h2 id="funktionen-kurz">Everything happens locally.</h2>
      <p>Restreaming, GPU worker, backend, database, MQTT broker and web interface run in Docker on your machine. Each camera is tapped only once, and images leave your network only if you explicitly configure it.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M7 20h10"/><path d="M8 9h3v4H8z"/></svg></span><h3>Live detection</h3><p>YOLO11 on the GPU, batched across all cameras, ByteTrack tracking, zones and overlays in the browser via WebRTC.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg></span><h3>Faces, plates &amp; pets</h3><p>InsightFace, fast-alpr and DINOv2. Unknown subjects get an ID, can be named and merged; a nightly run cleans up fragments.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8"/></svg></span><h3>“Where is my remote?”</h3><p>Open-vocabulary item tracking (YOLOE) with location hints like “probably on the table” and a daily change log.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h10M4 18h6"/><circle cx="18" cy="16" r="3"/></svg></span><h3>Rules &amp; actions</h3><p>Zone, class, identity, posture, gesture, time or sensor triggers → snapshot, clip, push, MQTT, webhook, PTZ or TV.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/></svg></span><h3>Push &amp; emergencies</h3><p>ntfy or Pushover with images, fall detection repeated until acknowledged, “please confirm” questions that teach the system.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><h3>Time machine</h3><p>A searchable image memory (SigLIP 2 + pgvector, no video): “red box in the hallway” returns the matching time ranges.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></span><h3>Ask the camera</h3><p>A local vision model answers questions about the current image and powers virtual sensors like “is the window open?”.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="2" y="7" width="20" height="13" rx="2"/><path d="m17 2-5 5-5-5"/></svg></span><h3>Home Assistant &amp; MQTT</h3><p>Events, per-camera counters, sensors and notifications on MQTT (read-only from outside), plus webhooks and a REST API with keys.</p></li>
    </ul>
    <p class="note">In detail: <a href="features.html">Features</a> · <a href="interface.html">Interface</a> · <a href="docs/index.html">Documentation</a>.</p>
  </div>
</section>

<section class="section alt" aria-labelledby="agenten-kurz">
  <div class="wrap split">
    <div>
      <p class="eyebrow">AI agents</p>
      <h2 id="agenten-kurz" class="h2-plain">Ask your assistant: “Where are my keys?”</h2>
      <p class="muted-lead">The <code>mcp</code> service exposes VisionGuard as a Model Context Protocol server. AI agents find items, check what changed since this morning, fetch a camera image or ask whether someone is at the door.</p>
      <ul class="checks">
        <li><strong>23 tools</strong> – from <code>find_object</code> and <code>what_changed</code> to <code>show_on_tv</code></li>
        <li><strong>API keys</strong> with <code>read</code> and <code>write</code> scopes, revocable at any time</li>
        <li><strong>Media</strong> only as signed, expiring links</li>
      </ul>
      <p class="note">Setup and tool list: <a href="ai-agents.html">AI agents</a>.</p>
    </div>
    <figure class="shot">
      <a href="../assets/img/gegenstaende.webp"><img src="../assets/img/gegenstaende-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="VisionGuard item list: visible things per room with probable location and time last seen"></a>
      <figcaption>Items per room – the same data an AI agent queries with <code>find_object</code>.</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="ablauf">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">How it works</p>
      <h2 id="ablauf">From camera image to notification.</h2>
      <p>Each camera is connected only once. go2rtc distributes the stream to the browser and the GPU worker, the worker reports detections via MQTT to the backend, which evaluates rules and runs actions.</p>
    </div>
    <ol class="steps">
      <li><h3>Receive</h3><p>go2rtc pulls the camera's main and sub stream and passes them to the browser via WebRTC and to the worker via RTSP.</p></li>
      <li><h3>Detect</h3><p>The worker detects and tracks objects, identifies faces, plates, pets, items and postures, and keeps the last seconds in RAM.</p></li>
      <li><h3>Decide</h3><p>The backend stores events, assigns identities and checks rules with zone, schedule, conditions and cooldown.</p></li>
      <li><h3>React</h3><p>Snapshot, clip from the ring buffer, push, MQTT, webhook, camera pan or an image on the TV – and everything available via REST or MCP.</p></li>
    </ol>
    <p class="note">Details: <a href="docs/architecture.html">Architecture</a> · <a href="docs/configuration.html">Configuration</a>.</p>
  </div>
</section>

<section class="section cta" aria-labelledby="start-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Try it</p>
      <h2 id="start-cta">Up and running with demo cameras in minutes.</h2>
      <p>Clone the repository, create <code>.env</code>, download the demo videos and run <code>docker compose up</code> – the demo profile starts two simulated cameras and two example rules.</p>
      <div class="buttons">
        <a class="btn primary" href="quickstart.html">Quickstart</a>
        <a class="btn" href="https://github.com/mupf-dev/vision-guard" rel="noopener">Repository on GitHub</a>
        <a class="btn" href="contribute.html">Contribute</a>
      </div>
    </div>
    <div class="status">
      <p><span class="tag">Requirements</span></p>
      <p>Docker with Compose v2 and an NVIDIA GPU with the NVIDIA Container Toolkit (driver 550 or later, CUDA 12.4). About 15 GB for images and 400 MB for models.</p>
      <p><a href="security.html">Privacy &amp; security</a></p>
    </div>
  </div>
</section>
:::
