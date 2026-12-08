# Changelog

[English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md)

## Unveröffentlicht

### Hinzugefügt

- Stabile Geräteidentität: Liefert die Firmware die WLAN-MAC des Routers, wird der Config-Entry darüber identifiziert. Wird derselbe Router unter einer neuen IP-Adresse erneut hinzugefügt, entsteht kein Duplikat mehr.
- Reconfigure-Flow: Die Router-Einstellungen lassen sich später ändern, ohne die Integration zu entfernen und neu hinzuzufügen.

### Geändert

- Vor dieser Version angelegte Einträge werden beim nächsten Start auf die MAC-basierte Identität umgestellt. Entitäten, Bereiche und Langzeitstatistiken bleiben erhalten. Einträge auf Firmware ohne MAC behalten ihre bisherige Kennung.

### Sicherheit

- `.github/workflows/hassfest.yml`: `permissions: contents: read` explizit gesetzt und `home-assistant/actions/hassfest` auf Commit `9e9565e` gepinnt (master, geprüft am 05.12.2026).
- `.github/dependabot.yml` für wöchentliche GitHub-Actions-Updates ergänzt.
- `SECURITY.md` und `SECURITY.de.md` mit vertraulicher Meldung und Geltungsbereich ergänzt.

### Dokumentation

- Sprachleiste und Badge-Anker in `README.md`, `README.de.md`, `README.fr.md` und `README.es.md` angeglichen; der Support-Block verwendet in allen vier Dateien dieselben Markdown-Badges. Französische und spanische README ergänzt.

## 2026.11.6

Fork-Release auf Basis des Upstream-Standes 2026.11.5. Veröffentlicht als Tag `2026.11.6` mit GitHub-Release und HACS-ZIP; kein Force-Push, keine Änderung an Upstream und keine Live-Änderung an Home Assistant/HACS.

### Geändert

- **Upstream-Sync:** Die neun fehlenden Commits bis `830b1fb` (Upstream-Release 2026.11.5) wurden per normalem Merge übernommen (Merge-Commit `2f681be`). Der forkspezifische Sponsoring-Commit `8d64d3a` und `.github/FUNDING.yml` bleiben erhalten. Beleg: lokale Historie des Release-Branches.
- **Version:** `2026.11.6` in `custom_components/zte_ng_router/manifest.json`. Dokumentation, Issue-Tracker und Codeowners zeigen nun auf `Ebenhoeh80`.
- **Sprachparität:** Neue deutsche README (`README.de.md`) mit Gegenlink in `README.md`; der HACS-Installationsbadge verweist auf `Ebenhoeh80`. Changelog und Release Notes liegen ebenfalls auf DE/EN vor.
- **Polling-Fehler 403/404:** Bei UBUS-Polling-Batches mit HTTP 403 oder 404 wird jetzt ein expliziter `ZtePollingError` ausgelöst und vom Koordinator als vollständiger Polling-Fehler gemeldet. Bei 403 wird die Sitzung für eine erneute Anmeldung invalidiert; es wird kein Passwortfehler behauptet. **Kein Upstream-Beleg:** Upstream enthält keine 403/404-Behandlung; dies ist eine forkseitige Ergänzung, offline getestet in `tests/test_polling_http_errors.py`, nicht live an einem Router verifiziert.
- **SMS-Datenschutz, Reauth, redigierte Diagnose:** Stammen aus Upstream (u. a. `7318cdb`, `bbd496f`, `423d07d`, `dc2a461`) und wurden unverändert übernommen. Beleg: Upstream-Commit-Historie sowie `sms_events.py`, `config_flow.py`, `diagnostics.py` und die entsprechenden README-Abschnitte. Keine neue Behauptung über Live-Verhalten.
- **HACS-ZIP:** `zte_ng_router.zip` ist in `hacs.json` als `filename` und in `.github/workflows/release-zip.yml` als Build-Artefakt konfiguriert. Beleg: diese Dateien. Der Workflow wird durch einen Tag-Push ausgelöst; in diesem Branch wurde kein Tag erstellt.

### Nicht verifiziert

- Kein Live-Test an einem Router und keine HACS-/Home-Assistant-Installation vorgenommen.
- Die 403/404-Behandlung ist bewusst auf UBUS-Polling-Batches begrenzt; GoForm und Einzelaktionen bleiben von dieser Ergänzung unberührt.
