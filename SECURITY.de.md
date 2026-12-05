# Sicherheitsrichtlinie

[English](SECURITY.md) · [Deutsch](SECURITY.de.md)

## Unterstützte Versionen

Sicherheitskorrekturen erhält das jeweils letzte veröffentlichte Release der Integration.
Bitte aktualisiere vor einer Meldung auf die neueste Version.

## Sicherheitslücke melden

Bitte **kein** öffentliches Issue für ein Sicherheitsproblem anlegen.

Nutze die vertrauliche Meldung über GitHub Security Advisories:

<https://github.com/Ebenhoeh80/ha-zte-ng-router/security/advisories/new>

Bitte angeben:

- eine Beschreibung des Problems und seiner Auswirkung,
- die betroffene Datei oder Komponente (zum Beispiel Config Flow, HTTP-Client, Diagnose oder Coordinator),
- eine Schritt-für-Schritt-Anleitung zum Nachstellen,
- Integrationsversion und Home-Assistant-Version,
- Proof-of-Concept-Code oder Logs mit entfernten Geheimnissen.

Füge niemals Router-Admin-Passwörter, WLAN-Schlüssel, SMS-Inhalte, Seriennummern, IMEIs oder
öffentliche IP-Adressen in ein Issue, einen Pull Request oder einen öffentlichen
Advisory-Entwurf ein. Diagnose-Downloads sind redigiert, prüfe sie aber vor dem Anhängen.

## Was du erwarten kannst

- Bestätigung innerhalb von 7 Tagen.
- Eine Bewertung und, falls bestätigt, einen Fix in einem Patch-Release.
- Nennung im Advisory und Changelog, wenn du genannt werden möchtest.

## Geltungsbereich

Im Geltungsbereich:

- der Integrationscode in `custom_components/zte_ng_router/`,
- Authentifizierung und Umgang mit Zugangsdaten,
- der HTTP-/HTTPS-Client und die TLS-Prüfung,
- Diagnose und Redaktion von Logs,
- die GitHub-Workflows und der Release-Prozess in diesem Repository.

Nicht im Geltungsbereich:

- Schwachstellen in der Router-Firmware selbst (bitte an den Hersteller melden),
- Schwachstellen in Home Assistant Core,
- Probleme, die physischen Zugriff auf den Router oder eine bereits kompromittierte Home-Assistant-Instanz voraussetzen.
