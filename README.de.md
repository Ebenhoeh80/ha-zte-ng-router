[![HACS Default](https://img.shields.io/badge/HACS-Default-orange.svg)](https://github.com/hacs/integration)
![Installation Count](https://img.shields.io/badge/dynamic/json?color=41BDF5&logo=home-assistant&label=integration%20usage&suffix=%20installs&cacheSeconds=15600&url=https://analytics.home-assistant.io/custom_integrations.json&query=$.zte_ng_router.total)

[English](README.md) · **Deutsch** · [Français](README.fr.md) · [Español](README.es.md)

# ZTE NG Router – Home Assistant Custom Integration

[![Sponsor auf GitHub](https://img.shields.io/badge/%E2%9D%A4%20Sponsor%20auf%20GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Ebenhoeh80)
[![Über PayPal spenden](https://img.shields.io/badge/%E2%9D%A4%20Über%20PayPal%20spenden-00457C.svg?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/pool/9p84qTHCFr?sr=wccr)
[![Buy Me a Coffee](https://img.shields.io/badge/%E2%98%95%20Buy%20me%20a%20coffee-FFDD00.svg?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/daneben)

Diese Integration richtet sich an **neuere ZTE-NG-Router-Plattformen** mit gemeinsamer Firmware- und API-Struktur.


### Unterstützte Modelle

- **ZTE G5TC** – 5G FWA / Indoor CPE
- **ZTE G5TS** – 5G Indoor CPE (Wi-Fi 6)
- **ZTE G5C**
- **ZTE G5 Max**
- **ZTE G5 Ultra**

<img width="241" height="340" alt="image" src="https://github.com/user-attachments/assets/5c20d64b-420c-4eb6-9755-0bcd7ee9628e" />
<img width="232" height="317" alt="image" src="https://github.com/user-attachments/assets/f106729c-4dea-4360-8d36-cc292df123d0" />

> ⚠️ Der Support hängt von **Firmware-Version und Anpassungen durch den Betreiber** ab. Bitte beachte, dass bei laufender Integration bei jedem Polling-Vorgang die WebUI-Anmeldung beendet wird, da diese Geräte nur eine einzige Anmeldung gleichzeitig erlauben.

Wenn Probleme mit dieser Integration auftreten, können die entsprechenden Informationen gerne über ein Issue gemeldet werden.

## Installation

Hier klicken, um HACS direkt in Home Assistant zu öffnen und diese Custom Integration zu installieren.

[![HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Ebenhoeh80&repository=ha-zte-ng-router&category=integration)

## Funktionen

Die Verfügbarkeit der Funktionen hängt von Router-Modell und Firmware ab.

- Verbindungsstatus und Laufzeit
- Zugangstechnologie (4G / 5G / NR)
- Funksignalwerte (RSRP, RSRQ, SINR, PCI, Bänder)
- WAN-/externe IP-Informationen
- Traffic-Zähler und aktuelle Durchsatzrate
- Tägliche Download-/Upload-Mengen sowie Paketfehler- und Paketverlust-Zähler über die gesamte Laufzeit
- Monatliche Limit-Einstellungen, Warnschwelle, Überschreitungsstatus und Zeitplan für die Traffic-Zurücksetzung (nur lesend)
- RAM-Auslastung passend zum Prozentwert der Router-WebUI (verfügbarer Speicher, auf ganze Prozent gerundet)
- Firmware-Update-Status, angebotene Version und Download-Fortschritt
- Manuelle Firmware-Prüfung und ein separater Button zum Starten des Updates
- GNSS-Breiten-/Längengrad mit Fix-Status, Quelle und der ursprünglichen Fix-Zeit des Routers
- Optionale WLAN-/LAN-Client-Tracker mit MAC/IP/Hostname und Präsenzverlauf
- SMS-Posteingang (Anzahl, ungelesen, Speicherkapazität + Zeitstempel der neuesten Nachricht)
- `zte_ng_router_sms_received`-Ereignis für eingehende SMS (siehe [Empfangene SMS](#empfangene-sms))
- SMS verfassen und senden (über Home-Assistant-Textfeld und Button)
- Geräteinformationen (Modell, Firmware, IMEI/ICCID, sofern verfügbar)
- Herunterladbare Diagnose mit ausgewählten Einstellungen, Anmeldemethode, Polling-Status und Firmware-Identität; ohne Router-URL oder Rohdaten
- Optionale Steuerung (z. B. Neustart, Mobilfunkdaten ein-/ausschalten)

Fehlt eine Funktion, bitte ein Issue zur Meldung eröffnen.

### Entitätsnamen

Entitätsnamen verwenden das standardmäßige Übersetzungssystem von Home Assistant mit englischen und deutschen Übersetzungen. Home Assistant ergänzt den Gerätenamen automatisch. Bestehende Entitäts-IDs, Unique-IDs, eigene Namen sowie Aktivierungs-/Deaktivierungsauswahlen bleiben erhalten. Hostnamen von Netzwerkclients werden nicht übersetzt.

### Polling-Gruppen

- **Schnell** (Standard 5 Sekunden): Download-/Upload-Raten, Zeitpunkt der Verbindung, CPU-/RAM-Auslastung, tägliche Download-/Upload-Mengen, Paketfehler und Paketverluste.
- **Langsam/vollständig** (Standard 60 Sekunden): andere Sensoren, einschließlich monatlichem Traffic, Data-Limit-Einstellungen/-Status, Zurücksetzungszeitplan, Firmware-Status/-Fortschritt und GNSS.

Beide Intervalle sind konfigurierbar. Tages- und Paketzähler werden bereits von der schnellen Traffic-Abfrage geliefert; RAM ergänzt `meminfo` in der bestehenden CPU-Abfrage. Diese Sensoren erzeugen daher keine zusätzlichen HTTP-Requests im schnellen Polling-Zyklus. Manuelle Firmware-Aktionen fordern eine vollständige Aktualisierung an, ohne Firmware-Metadaten dauerhaft in das schnelle Polling aufzunehmen.

### Netzwerk-Client-Tracking

1. Im Konfigurationsdialog der Integration **Track network clients (Wi-Fi and LAN)** aktivieren.
2. Nach der Erkennung **Einstellungen > Geräte & Dienste > Entitäten** öffnen, nach dieser Integration filtern und deaktivierte Entitäten einbeziehen. Die gewünschten Tracker aktivieren.
3. Diese `device_tracker`-Entitäten zu einem Dashboard, einer Automatisierung oder einer Person unter **Einstellungen > Personen** hinzufügen. Neue Tracker sind standardmäßig deaktiviert; spätere Aktivierungs-/Deaktivierungsauswahlen bleiben erhalten.

Das Tracking ist standardmäßig ausgeschaltet und verursacht bei ausgeschaltetem Zustand keine Anfragen. Wenn aktiviert, werden Client-Listen beim langsamen/vollständigen Polling gelesen, nicht beim schnellen Polling. UBUS-Router mit `router_wireless_access_list` und `router_lan_access_list` werden unterstützt; es wird keine GoForm-Client-API erfunden. Sowohl aktive WLAN- als auch kabelgebundene LAN-Clients werden verfolgt, keine Offline-/DHCP-Lease-Listen. Gast-/Mesh-/Switch-Abdeckung hängt davon ab, was der Router meldet. Der LAN-Aufruf teilt sich den Client-Batch mit den WLAN-Seiten und der abschließenden Zählerprüfung, sodass im langsamen Polling-Zyklus keine weitere HTTP-Anfrage entsteht.

Jeder Tracker wird über den Konfigurationseintrag und die normalisierte MAC identifiziert; wechselnde IP-Adressen oder Hostnamen erzeugen keine doppelten Entitäten. Er stellt Hostname, IPv4, IPv6 (sofern angegeben), rohes `interface_type` und UTC-`last_seen` bereit. Es wird keine Band-/SSID-Zuordnung erfunden. `connection_type` ist `wifi`, `lan` oder `wifi+lan`, wenn eine MAC in beiden Listen erscheint; `connection_types` stellt diese Werte zusätzlich als Liste bereit. Dieselbe MAC behält einen Tracker, wenn sich der Verbindungstyp ändert. Getrennte kabelgebundene und drahtlose MACs bleiben getrennte Tracker, da ihre physische Identität nicht ableitbar ist. IP-Adressen getrennter Tracker sind zuletzt bekannte Werte. MAC-/IP-/Hostnamen aus der Client-Liste werden nicht in rohe Polling-Logs geschrieben.

`home` bedeutet auf dem WLAN oder LAN dieses Routers gesehen worden zu sein, kein Beweis dafür, dass sich eine Person physisch zu Hause befindet. Eine Rückkehr wird beim nächsten erfolgreichen Polling-Vorgang gemeldet. Abwesenheit wird erst nach der **Client absence grace period** (Standard 180 Sekunden, konfigurierbar 0–3600) gemeldet, beginnend mit dem ersten vollständigen Snapshot ohne diesen Client. Mit dem Standard-Intervall für langsame Abfragen dauert die Erkennung einer Abwesenheit daher etwa 3–4 Minuten. Alle Seiten und die endgültigen Gerätezahlen müssen übereinstimmen, bevor Abwesenheit bestätigt wird. Fällt eine Client-Liste aus, bleiben Sichtungen aus der anderen nutzbar, fehlende Clients werden jedoch nicht als abwesend gemeldet, sondern nicht verfügbar. Ändernde Zahlen oder Ausfall beider Listen lassen alle Tracker nicht verfügbar werden; andere Sensoren bleiben nutzbar. Polling-Pausen frieren den letzten Zustand ein und setzen die Abwesenheits-Gnadenfrist zurück. Neustarts stellen bestehende Tracker-Identitäten und die `last_seen`-Metadaten aktivierter Tracker wieder her, aber keinen angenommenen Präsenzzustand. Offline-Clients können nach einem Neustart unbekannt bleiben, bis die Gnadenfrist bestätigt wurde.

Telefone mit rotierenden privaten MAC-Adressen können als neue Clients erscheinen. Dies ist ein reines Tracking: Es blockiert, trennt oder ändert keine Clients/Router.

### Firmware und GNSS

Firmware-Metadaten und GNSS werden beim normalen vollständigen Polling gelesen, nicht beim schnellen Polling. Das Lesen des Firmware-Status sucht nicht nach Updates und startet keine Downloads. Mit **Check Firmware Update** wird der Router zur Suche aufgefordert; spätere Polling-Vorgänge zeigen das Ergebnis. **Start Firmware Update** ist nur verfügbar, wenn der gemeldete Zustand ein Update oder ein heruntergeladenes Paket anbietet. Vor dem Freigeben des Downloads oder dem Start der Installation wird dieser Zustand erneut geprüft. Je nach Firmware kann das Freigeben eines Downloads auch die Installation und einen Neustart auslösen, wodurch die Internetverbindung unterbrochen wird. Diese Integration startet automatisch kein Firmware-Update. Die Steuerelemente verwenden die von der Router-WebUI definierten UBUS-Methoden; nicht unterstützte APIs werden nicht erfunden. Die Installation wurde nicht live getestet, um die Verbindung nicht zu unterbrechen.

GNSS-Koordinaten können eine gespeicherte Position statt eines aktuellen Fixes sein. Vor der Verwendung als aktuell **GNSS Fix** und das Attribut `fix_time` prüfen. Koordinaten erscheinen nicht in rohen Polling-Debug-Logs. Täglicher Traffic verwendet die Tagesgrenze des Routers, nicht eine separat berechnete Mitternachtszurücksetzung von Home Assistant. Optionale Fehler beim Lesen von Firmware/GNSS verhindern nicht die Aktualisierung anderer Sensoren.

### Data Limits

Das normale vollständige Polling liest ebenfalls `get_wwandst_monthlimit` und `get_wwandst_clearday` im bestehenden monatlichen Batch. Sensoren zeigen, ob das Limit aktiviert ist, seinen Typ und konfigurierten Wert, die Warnschwelle, den Überschreitungsstatus, die automatische Zählerzurücksetzung und den monatlichen Zurücksetzungstag (1–31). Deaktivierte Limits behalten ihre konfigurierten Werte. Fehlende/nicht unterstützte Felder sind unbekannt, nicht angenommen als null oder aus. Diese Sensoren ändern nie Einstellungen.

**Data Limit Value** behält den Integer-Wert des Routers ohne Statistik oder angenommene Byte-/GB-Umrechnung. Sein Attribut `value_unit` ist `s` für ein Verbindungszeit-Limit (wie vom WebUI-Dienst definiert) und `router_native` für ein Volumenlimit; die Volumeneinheit wurde nicht verifiziert. Der Zurücksetzungstag ist eine Monatszahl, kein Zeitstempel.

## Authentifizierung

Die Integration prüft die Router-Anmeldung während der Einrichtung. Wenn der Router bestätigt, dass er das gespeicherte Passwort abgelehnt hat, fragt Home Assistant nach dem neuen Passwort und das Polling pausiert. Verbindungsfehler oder mehrdeutige Anmeldeantworten lösen keine Reauthentifizierung aus.

## Voraussetzungen

- Lokale Netzwerkverbindung zwischen Home Assistant und der Router-IP

## HTTP und HTTPS

Die Router-URL mit dem von der Firmware unterstützten Protokoll verwenden. HTTP funktioniert weiterhin ohne zusätzlichen Zustimmungsschalter. HTTPS wird bereits unterstützt, und **Verify TLS certificate** behält sein bisheriges Verhalten.

Für ein selbstsigniertes HTTPS-Zertifikat kann optional dessen **SHA-256-Fingerprint** bei der Einrichtung oder in den Integrationsoptionen eingegeben werden. Fingerprint vor der Eingabe aus einer vertrauenswürdigen, unabhängigen Quelle prüfen. Das Feld akzeptiert 64 hexadezimale Zeichen, mit optionalen Doppelpunkten sowie Groß-/Kleinschreibung.

Ein Fingerprint hat Vorrang vor **Verify TLS certificate** und prüft das exakte Serverzertifikat statt seiner CA-Kette. Er gilt für die Anmeldeprüfung, Reauthentifizierung, UBUS und GoForm. Fixierte Verbindungen folgen keinen Weiterleitungen; die direkte HTTPS-URL des Routers verwenden. Eine Zertifikatsänderung wird abgelehnt, bis der Fingerprint geprüft und aktualisiert wurde. Es gibt keinen unsicheren erneuten Versuch und kein Downgrade auf HTTP.

Fingerprint leer lassen, um die bestehende Prüfeinstellung zu verwenden; das Leeren stellt diese Einstellung wieder her. HTTP hat kein Zertifikat, daher beim Wechsel zu HTTP einen vorhandenen Fingerprint entfernen. Bestehende Einträge benötigen keine Migration oder Änderungen.

## Empfangene SMS

Standardmäßig zeigt der Sensor `Latest SMS` den Zeitstempel der neuesten Nachricht und Posteingangs-Metadaten, ohne Absendernummern oder Nachrichtentext. Bestehende Automatisierungen mit `latest_number`, `latest_text`, `recent_messages` oder dem früheren Sensorzustand können weiter funktionieren: In den Integrationsoptionen **Restore the SMS preview in the Latest SMS sensor** aktivieren, um das alte Verhalten zurückzuerhalten.

Neu erkannte eingehende Nachrichten lösen `zte_ng_router_sms_received` aus. Das Ereignis enthält `entry_id`, `name`, `id` und `date`. Der erste erfolgreiche Posteingangs-Lesevorgang nach Start oder Neuladen legt die Basis fest, ohne Ereignisse auszulösen. Um `number` und `text` aufzunehmen, **Include sender and text in received SMS events** aktivieren. Diese Option ist unabhängig von der Sensor-Vorschau:

```yaml
triggers:
  - trigger: event
    event_type: zte_ng_router_sms_received
actions:
  - action: notify.notify
    data:
      message: "SMS from {{ trigger.event.data.number }}: {{ trigger.event.data.text }}"
```

Inhalte, für die man sich entschieden hat, können für andere Home-Assistant-Nutzer sichtbar sein und im Recorder gespeichert werden. Um künftige Ereignis-Payloads aus der Datenbank fernzuhalten, `zte_ng_router_sms_received` zu
[den ausgeschlossenen Ereignistypen des Recorders](https://www.home-assistant.io/integrations/recorder/#event_types)
hinzufügen. Das Deaktivieren einer der beiden Optionen löscht bereits gespeicherte Daten nicht.

## SMS-Verschlüsselung

Einige Firmware-Versionen, darunter die in [Issue #8](https://github.com/rosenrot00/ha-zte-ng-router/issues/8) gemeldete G51F / MC7510, erfordern AES-GCM-Verschlüsselung für SMS-Empfänger und Nachrichtentexte. Die Integration verwendet automatisch Firmware-/Modellkennungen aus dem normalen Polling sowie das tatsächlich vom Router zurückgegebene SMS-Format. AES-GCM-Felder werden erst nach erfolgreicher authentifizierter Entschlüsselung erkannt; bestehende Router mit Klartextfeldern wie G5TC behalten ihre Behandlung. Der Modellhinweis G51F / MC7510 stammt aus der Issue-Meldung und wurde nicht live an einem G51F getestet.

Eine manuelle Auswahl von Router-Modell oder Verschlüsselung ist nicht nötig. Bestehende Installationen funktionieren ohne Neukonfiguration; alte gespeicherte Modellauswahlen werden ignoriert. Wenn weder Metadaten noch Posteingangsnachrichten das SMS-Format erkennen lassen (z. B. unbekanntes Modell mit leerem Posteingang), wird das Senden mit einer erklärenden Fehlermeldung blockiert, statt zu raten oder eine Test-SMS zu senden. SMS-Lesevorgänge bleiben gebündelt. Fehlgeschlagene Sendungen werden nicht mit einem anderen Verschlüsselungsmodus wiederholt.

---

## ❤️ Dieses Projekt unterstützen

<div align="center">

**Dieser Fork wird in meiner Freizeit gepflegt; die ursprüngliche Integration stammt von [rosenrot00](https://github.com/rosenrot00/ha-zte-ng-router). Ein freiwilliger Beitrag deckt Zeit und Test-Hardware ab.**
Sponsoring ist freiwillig und kauft keine Unterstützung, Funktionen oder Reaktionszeiten. Jeder Beitrag, so klein er auch ist, hilft. Vielen Dank! 🙏

</div>

[![Sponsor auf GitHub](https://img.shields.io/badge/%E2%9D%A4%20Sponsor%20auf%20GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/Ebenhoeh80)
[![Über PayPal spenden](https://img.shields.io/badge/%E2%9D%A4%20Über%20PayPal%20spenden-00457C.svg?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/pool/9p84qTHCFr?sr=wccr)
[![Buy Me a Coffee](https://img.shields.io/badge/%E2%98%95%20Buy%20me%20a%20coffee-FFDD00.svg?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/daneben)
