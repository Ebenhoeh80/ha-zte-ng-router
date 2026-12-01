# Release Notes 2026.11.6

[English](RELEASE_NOTES.md) · [Deutsch](RELEASE_NOTES.de.md)

Dieser Fork-Release hebt den Rückstand gegenüber Upstream auf. Er wird als Tag `2026.11.6` mit GitHub-Release und HACS-ZIP veröffentlicht. Es gab keinen Force-Push und keine Änderung an bestehenden Tags oder an Upstream.

## Inhalt

- **Upstream 2026.11.5 übernommen:** Neun fehlende Commits bis `830b1fb` per normalem Merge; der Sponsoring-Commit des Forks bleibt erhalten (Merge-Commit `2f681be`).
- **SMS-Datenschutz / Reauth / redigierte Diagnose:** Bereits in Upstream enthalten (`7318cdb`, `bbd496f`, `423d07d`, `dc2a461`) und unverändert übernommen. Keine forkseitige Neuerung.
- **Vollständige Polling-Fehler bei 403/404:** Upstream bietet dafür keine Behandlung. Im Fork wurde `ZtePollingError` für UBUS-Polling-Batches ergänzt und offline getestet; kein Live-Beleg.
- **Version 2026.11.6:** Im Manifest gesetzt; Dokumentation, Issue-Tracker und Codeowners verweisen auf `Ebenhoeh80`.
- **HACS-ZIP `zte_ng_router.zip`:** In `hacs.json` und `.github/workflows/release-zip.yml` konfiguriert. Der Workflow baut die ZIP bei einem Tag-Push; dieser Branch enthält keinen Tag.

## Dokumentation

- [README (DE)](README.de.md) · [README (EN)](README.md)
- [Changelog (DE)](CHANGELOG.md) · [Changelog (EN)](CHANGELOG.en.md)

## Bekannte Grenzen

Nur offline geprüft. Kein Router-Live-Test, keine Installation in Home Assistant oder HACS. Die 403/404-Behandlung gilt ausschließlich für UBUS-Polling-Batches.
