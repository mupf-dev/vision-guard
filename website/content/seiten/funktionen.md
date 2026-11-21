title: Funktionen
summary: Was VisionGuard kann – Live-Erkennung, Identitäten, Gegenstände, Regeln, Push und Notfälle, virtuelle Sensoren, Zeitmaschine, PTZ, Fernseher, MQTT, Mehrsprachigkeit.
toc: ja
---
VisionGuard ist eine selbst gehostete, Docker-basierte Videoanalyse für Netzwerkkameras. Die Streams werden
**nicht dauerhaft aufgezeichnet**, sondern live von KI ausgewertet: Objekte, Personen, Tiere und Fahrzeuge werden
erkannt, verfolgt und – auf Wunsch – identifiziert. Regeln entscheiden, was passiert: Schnappschuss, Videoclip aus dem
RAM-Ringpuffer, Push aufs Handy, MQTT-Nachricht oder Webhook.

## Live-Ansicht und Erkennung {#erkennung}

- **Kachelansicht** mit 1–16 Kameras, Erkennungsrahmen, Zonen und einem Live-Ereignisstrom
- **Objekterkennung** mit YOLO11 auf einer NVIDIA-GPU, gebündelt über alle Kameras, Tracking mit ByteTrack
- **Ereignisse** mit Filtern, Schnappschüssen, Clips und Statistik
- **Kamerazustand:** verdeckt, unscharf, zu dunkel, eingefroren oder verschoben – mit Benachrichtigung

## Identitäten {#identitaeten}

- **Gesichter** (InsightFace), **Kennzeichen** (fast-alpr) und **Haustiere** (DINOv2-Merkmale)
- Unbekannte bekommen automatisch eine Nummer („Person #12“) und lassen sich später benennen oder zusammenführen.
- Gesichter werden je Track gesammelt und nach Qualität bewertet (Größe, Kopfhaltung, Schärfe); bei Kameras über
  1920 px werden sie aus der vollen Auflösung ausgeschnitten.
- Mehrfachauswahl zum Zusammenführen oder Löschen, mit Verlauf und Rückgängig.
- Ein **Nachtlauf** bündelt Bruchstücke, pflegt die Bildergalerie und passt die Schwellen je Person an. Standard ist
  ein Probelauf mit Vorschau; übernommen wird erst nach Freigabe in den Einstellungen.
- **Anwesenheit:** wer gerade wo ist, über Kameras hinweg auch ohne Gesicht (Wiedererkennung, nur im Speicher).

## Gegenstände {#gegenstaende}

- Offenes Vokabular mit YOLOE: 50 Alltagsgegenstände, erweiterbar
- Ortsangaben („wahrscheinlich auf dem Tisch“), Änderungen seit gestern
- Eigene, ganz bestimmte Dinge („mein Schlüsselbund“); Suche auch auf Deutsch

## Regeln und Aktionen {#regeln}

Eine Regel liest sich wie ein Satz: *Wenn eine unbekannte Person die Zone Tor betritt → Schnappschuss, Clip, MQTT.*

| Baustein | Möglichkeiten |
|---|---|
| Wo | Kamera, Zone |
| Was | Objektklasse, Konfidenz, Identität (bekannt, unbekannt, bestimmt) |
| Wann | Betreten, Verlassen, Verweilen, Haltung, Geste, Uhrzeit, Sensor; Zeitplan und Abklingzeit |
| Bedingungen | Gegenstand fehlt, Wetter, Sensorzustand |
| Aktionen | Schnappschuss, Clip, MQTT, Webhook, Push, Kamera schwenken, auf dem Fernseher zeigen |

## Benachrichtigungen und Notfälle {#push}

- **Push** an ntfy oder Pushover, mit Bild und Antwortlinks
- **Notfälle** wie ein Sturz („liegt am Boden“) werden wiederholt, bis jemand bestätigt.
- **Bitte bestätigen:** Bei unsicheren Erkennungen fragt VisionGuard nach – in der Oberfläche, per Push oder über
  einen KI-Agenten – und lernt aus der Antwort.
- **Haltung, Stürze und Gesten** (Pose-Modell): „liegt am Boden“ als Auslöser, Handzeichen als Schalter
- **Tagesbericht** aus einer Vorlage, optional von einem Sprachmodell über einen OpenAI-kompatiblen Endpunkt
  formuliert – per Push, MQTT, Webhook oder E-Mail

## Virtuelle Sensoren und Vorräte {#sensoren}

Bildbereiche werden zu Schaltern: Licht an oder aus über die Helligkeit, Blinken, Referenzbilder, gezählte
Gegenstände, Füllstand oder eine Frage an das Vision-Modell (ja/nein, Anzahl bis 3, „leer“). Sensoren dienen als
Regelauslöser und -bedingung und stehen per MQTT und MCP bereit. Was zur Neige geht, landet automatisch auf der
Einkaufsliste.

## Haustiere {#haustiere}

Ein **Tiertagebuch** zählt Besuche an Futter, Wasser und Katzenklo je Zone und vergleicht sie mit dem üblichen
Bereich.

## Zeitmaschine und „Die Kamera fragen“ {#zeitmaschine}

- **Zeitmaschine:** je Kamera ein optionales Bildgedächtnis (Bildmerkmale und 256-px-Vorschau, kein Video). Die Suche
  in eigenen Worten („roter Karton im Flur“) liefert Zeiträume mit Filmstreifen – auch über MCP.
- **Die Kamera fragen:** Fragen zum aktuellen Bild beantwortet ein lokales Vision-Modell (Moondream, Dienst `vlm`,
  optional).

## Schwenkkameras und Fernseher {#ptz}

- **PTZ über ONVIF:** Steuerkreuz in der Live-Ansicht, Positionen und Grundstellung direkt dort speichern,
  zeitgesteuerte Rundgänge, Verfolgen von Personen und Tieren, Regelaktion „Kamera schwenken“. Zonen, Gegenstände
  und Sensoren gelten für die Grundstellung und pausieren, solange die Kamera woanders hinschaut.
- **Live-Bild auf dem Fernseher (DLNA):** Regelaktion „auf dem Fernseher zeigen“ – zum Beispiel Person an der Tür →
  Kamera 60 Sekunden im Vollbild, danach zurück zum Programm. Getestet mit Samsung (Tizen).

## Anbindung {#anbindung}

- **MQTT** nach außen (z. B. Home Assistant): alle Ereignisse, Zähler je Kamera und Objektklasse, Sensoren. Von
  außen nur lesend, über einen eigenen Listener.
- **REST-API** und **Webhooks**, API-Schlüssel mit den Rechten `read` und `write`
- **MCP-Server** für KI-Agenten – siehe [KI-Agenten](ki-agenten.html)
- **YouTube-Livestreams** als Kameraquelle (öffentliche Stadt- oder Verkehrskameras); der Stream wird nur live
  ausgewertet, nicht gespeichert.

## Verwaltung {#verwaltung}

Kameras mit Verbindungstest, Zoneneditor, Regeleditor, Einstellungen (Aufbewahrung, Erkennungsschwellen, Nachtlauf,
Push-Ziele, Fernseher, MQTT), Systemstatus mit GPU-Auslastung und Modellen.

## Sprachen {#sprachen}

- Die Oberfläche gibt es auf **Englisch** (Standard) und **Deutsch**. Die Sprache wird je Browser gewählt (Globus im
  Kopf) und folgt sonst der Browsersprache.
- Die **Systemsprache** gilt für alles, was ohne Browser entsteht: Benachrichtigungen, Tagesbericht, Rückfragen,
  MQTT-Texte und MCP-Antworten.
- Eine neue Sprache braucht nur Übersetzungsdateien – siehe [Mitmachen](mitmachen.html#uebersetzen).
