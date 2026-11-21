title: Datenschutz & Sicherheit
summary: Privacy by Design in VisionGuard – lokale Verarbeitung, Umgang mit biometrischen Daten, Zugangsdaten, API-Schlüssel und Medienlinks.
toc: ja
---
VisionGuard verarbeitet Bilder aus Wohnungen, Häusern und Grundstücken. Deshalb ist es so gebaut, dass möglichst wenig
gespeichert wird und nichts ungefragt das eigene Netz verlässt.

## Läuft auf deiner Hardware {#lokal}

- Alle Dienste laufen in Docker auf deinem Rechner. Cloud-Modelle sind je Kamera **ausdrücklich einzuschalten**;
  standardmäßig verlässt nichts dein Netz.
- **Keine Daueraufzeichnung:** Clips entstehen nur aus einem RAM-Ringpuffer, wenn eine Regel auslöst.
- Die Zeitmaschine speichert nur Bildmerkmale und kleine Vorschaubilder, kein Video – und nur für Kameras, bei denen
  sie eingeschaltet ist.

## Biometrische Daten {#biometrie}

- Gesichtserkennung verarbeitet **biometrische Daten** (Art. 9 DSGVO). Die Identifikation lässt sich je Kamera
  abschalten; Aufbewahrungsfristen stehen unter *Verwaltung → Einstellungen*.
- Die **Wiedererkennung über Kameras hinweg** (Anwesenheit ohne Gesicht) bleibt nur im Speicher und läuft
  automatisch ab.
- Bei öffentlichen Webcams (z. B. YouTube-Livestreams) Gesichts- und Kennzeichenerkennung für diese Kamera abschalten.

## Zugangsdaten und Schlüssel {#zugang}

- **Kamera-Zugangsdaten bleiben im Backend:** in der API maskiert, nie an den Worker weitergegeben, nie protokolliert.
- **Medien** (Schnappschüsse, Clips, Vorschaubilder) gehen nur als **signierte, ablaufende Links** hinaus.
- **API-Schlüssel** haben die Rechte `read` oder `write`, werden nur einmal angezeigt und lassen sich widerrufen.
- Einstellungen mit Außenwirkung (Push-Ziele, Sprachmodell, Standort, Berichtsversand, öffentliche Adresse) lassen
  sich nur nach Anmeldung im Browser ändern, nicht per API-Schlüssel.
- **Anmeldung** mit begrenzten Fehlversuchen (höchstens 5 pro Minute und IP). Mit einem schwachen Passwort ist die
  Anmeldung nur aus privaten Netzen möglich. `SECRET_KEY` muss mindestens 32 Zeichen lang sein, sonst startet das
  Backend nicht.
- Die API-Dokumentation unter `/api/docs` ist standardmäßig nur mit Anmeldung oder API-Schlüssel erreichbar.

## MQTT {#mqtt}

Der Broker hat zwei Zugänge: intern im Docker-Netz mit vollem Zugriff, nach außen ein eigener Port, der **nur lesen**
darf. Home Assistant und andere Systeme sehen Ereignisse, Zähler und Sensoren, können aber nichts auslösen.

## Betrieb im Internet {#internet}

Port 8080 nicht direkt freigeben. Einen Reverse-Proxy mit TLS oder einen Tunnel davorsetzen – Einzelheiten unter
[KI-Agenten › Zugriff von außen](ki-agenten.html#zugriff).

## Sicherheitslücke melden {#melden}

Bitte nicht als öffentliches Issue, sondern über die private Meldefunktion des Repositorys – siehe
[Mitmachen](mitmachen.html#sicherheit).
