title: Interface
summary: A tour through the VisionGuard web interface – live view, events, identities, items, time machine, rules, sensors, administration and phone layout.
wide: ja
de: oberflaeche
---
::: html
<p class="shot-intro">A tour through the web interface, recorded with the demo data that ships with the frontend – no real people are shown. Click an image to open the large version. The interface is available in English and German; the screenshots show the English version.</p>
:::

## Live view {#live}

::: html
<figure class="shot">
  <a href="../assets/img/live.webp"><img src="../assets/img/live.webp" width="1440" height="900" loading="lazy" decoding="async" alt="Live view: Tiles with detections, zones and a live event feed."></a>
  <figcaption><strong>Live view.</strong> Tiles with detections, zones and a live event feed.</figcaption>
</figure>
:::

## Tour {#tour}

::: html
<div class="shot-grid">
<figure class="shot">
  <a href="../assets/img/live-fokus.webp"><img src="../assets/img/live-fokus-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Camera focus view: Single camera with overlays, latest events and the PTZ control pad – save the current view as home position or as a named position."></a>
  <figcaption><strong>Camera focus view.</strong> Single camera with overlays, latest events and the PTZ control pad – save the current view as home position or as a named position.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/notfall.webp"><img src="../assets/img/notfall-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Emergency banner: A person lying on the floor triggers a repeating alert until someone acknowledges it."></a>
  <figcaption><strong>Emergency banner.</strong> A person lying on the floor triggers a repeating alert until someone acknowledges it.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/ereignisse.webp"><img src="../assets/img/ereignisse-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Events: Every tracked object becomes an event with thumbnail, identity, zones, rules, snapshot and clip."></a>
  <figcaption><strong>Events.</strong> Every tracked object becomes an event with thumbnail, identity, zones, rules, snapshot and clip.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/identitaeten.webp"><img src="../assets/img/identitaeten-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Identities: Faces, plates and pets – name them, merge fragments in bulk or let the nightly run do it."></a>
  <figcaption><strong>Identities.</strong> Faces, plates and pets – name them, merge fragments in bulk or let the nightly run do it.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/gegenstaende.webp"><img src="../assets/img/gegenstaende-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Items: Open-vocabulary inventory per room: what is visible, where it probably is and since when."></a>
  <figcaption><strong>Items.</strong> Open-vocabulary inventory per room: what is visible, where it probably is and since when.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/zeitmaschine.webp"><img src="../assets/img/zeitmaschine-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Time machine: Search the image memory in your own words and get time ranges with a filmstrip."></a>
  <figcaption><strong>Time machine.</strong> Search the image memory in your own words and get time ranges with a filmstrip.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/anwesenheit.webp"><img src="../assets/img/anwesenheit-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Presence: Who is where right now – by face, pet recognition or re-identification across cameras."></a>
  <figcaption><strong>Presence.</strong> Who is where right now – by face, pet recognition or re-identification across cameras.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/tiere.webp"><img src="../assets/img/tiere-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Pet diary: Visits to food, water and litter box per pet, compared with the usual range."></a>
  <figcaption><strong>Pet diary.</strong> Visits to food, water and litter box per pet, compared with the usual range.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/vorraete.webp"><img src="../assets/img/vorraete-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Supplies &amp; shopping list: Virtual sensors watch your supplies; empty ones land on the shopping list."></a>
  <figcaption><strong>Supplies &amp; shopping list.</strong> Virtual sensors watch your supplies; empty ones land on the shopping list.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/bestaetigen.webp"><img src="../assets/img/bestaetigen-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Please confirm: Uncertain detections become short yes/no questions – answered in the UI, via push or by an AI agent."></a>
  <figcaption><strong>Please confirm.</strong> Uncertain detections become short yes/no questions – answered in the UI, via push or by an AI agent.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/hinweise.webp"><img src="../assets/img/hinweise-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Notifications: Rule hits, camera health and reminders with push delivery status."></a>
  <figcaption><strong>Notifications.</strong> Rule hits, camera health and reminders with push delivery status.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/berichte.webp"><img src="../assets/img/berichte-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Daily report: A summary of the day: people, vehicles, animals, items and rules – optionally written by an LLM."></a>
  <figcaption><strong>Daily report.</strong> A summary of the day: people, vehicles, animals, items and rules – optionally written by an LLM.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/regel-editor.webp"><img src="../assets/img/regel-editor-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Rule editor: Where, what and when – with conditions, schedules, cooldown and actions."></a>
  <figcaption><strong>Rule editor.</strong> Where, what and when – with conditions, schedules, cooldown and actions.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/regeln.webp"><img src="../assets/img/regeln-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Rules: Each rule reads like a sentence: “When an unknown person enters zone Gate → snapshot, clip, MQTT”."></a>
  <figcaption><strong>Rules.</strong> Each rule reads like a sentence: “When an unknown person enters zone Gate → snapshot, clip, MQTT”.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/sensoren.webp"><img src="../assets/img/sensoren-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Virtual sensors: Image regions become switches: brightness, blinking, references, item counts, fill level or a question to the vision model."></a>
  <figcaption><strong>Virtual sensors.</strong> Image regions become switches: brightness, blinking, references, item counts, fill level or a question to the vision model.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/kameras.webp"><img src="../assets/img/kameras-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Cameras: Streams, analysis parameters, zones, items, health checks and PTZ per camera."></a>
  <figcaption><strong>Cameras.</strong> Streams, analysis parameters, zones, items, health checks and PTZ per camera.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/statistik.webp"><img src="../assets/img/statistik-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Statistics: Detections per hour, object class and camera."></a>
  <figcaption><strong>Statistics.</strong> Detections per hour, object class and camera.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/system.webp"><img src="../assets/img/system-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="System: Worker, GPU, models and connections at a glance."></a>
  <figcaption><strong>System.</strong> Worker, GPU, models and connections at a glance.</figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/einstellungen.webp"><img src="../assets/img/einstellungen-sm.webp" width="720" height="450" loading="lazy" decoding="async" alt="Settings: Retention, recognition thresholds, nightly run, push targets, TV, MQTT and more."></a>
  <figcaption><strong>Settings.</strong> Retention, recognition thresholds, nightly run, push targets, TV, MQTT and more.</figcaption>
</figure>
</div>
:::

## On the phone {#phone}

The interface adapts to narrow screens.

::: html
<div class="shot-grid" style="max-width:44rem">
<figure class="shot">
  <a href="../assets/img/mobil-gegenstaende.webp"><img src="../assets/img/mobil-gegenstaende-sm.webp" width="333" height="720" loading="lazy" decoding="async" alt="Items on the phone"></a>
  <figcaption><strong>Items on the phone</strong></figcaption>
</figure>
<figure class="shot">
  <a href="../assets/img/mobil-identitaeten.webp"><img src="../assets/img/mobil-identitaeten-sm.webp" width="333" height="720" loading="lazy" decoding="async" alt="Identities on the phone"></a>
  <figcaption><strong>Identities on the phone</strong></figcaption>
</figure>
</div>
:::
