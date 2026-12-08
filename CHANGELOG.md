# Changelog

[English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md)

## Unreleased

### Added

- Stable device identity: when the firmware reports the router's WLAN MAC, the config entry is identified by it. Adding the same router again under a new IP address no longer creates a duplicate entry.
- Reconfigure flow: the router settings can be changed later without removing and re-adding the integration.

### Changed

- Entries created before this version are moved to the MAC-based identity on the next start. Entities, areas and long-term statistics are kept. Entries on firmware without a MAC keep their previous identifier.

### Security

- `.github/workflows/hassfest.yml`: set `permissions: contents: read` explicitly and pin `home-assistant/actions/hassfest` to commit `9e9565e` (master, reviewed 2026-12-05).
- Added `.github/dependabot.yml` for weekly GitHub Actions updates.
- Added `SECURITY.md` and `SECURITY.de.md` with the private vulnerability reporting process and scope.

### Documentation

- Language bar and badge anchors aligned across `README.md`, `README.de.md`, `README.fr.md` and `README.es.md`; the Support block uses the same Markdown badges in all four files. Added the French and Spanish READMEs.

## 2026.11.6

Fork release based on upstream 2026.11.5. Published as tag `2026.11.6` with a GitHub release and HACS ZIP; no force-push, no change to upstream and no live change to Home Assistant/HACS.

### Changed

- **Upstream sync:** The nine missing commits up to `830b1fb` (upstream release 2026.11.5) were merged normally (merge commit `2f681be`). The fork-specific sponsoring commit `8d64d3a` and `.github/FUNDING.yml` are preserved. Evidence: local history of the release branch.
- **Version:** `2026.11.6` in `custom_components/zte_ng_router/manifest.json`. Documentation, issue tracker, and codeowners now point to `Ebenhoeh80`.
- **Language parity:** Added a German README (`README.de.md`) with a reciprocal link from `README.md`; the HACS install badge points to `Ebenhoeh80`. Changelog and release notes are available in DE/EN as well.
- **Polling errors 403/404:** UBUS polling batches that fail with HTTP 403 or 404 now raise an explicit `ZtePollingError`, which the coordinator reports as a complete polling failure. For 403 the session is invalidated for a fresh login; no rejected-password claim is made. **No upstream evidence:** upstream has no 403/404 handling; this is a fork addition, tested offline in `tests/test_polling_http_errors.py`, not verified live on a router.
- **SMS privacy, reauth, redacted diagnostics:** These come from upstream (notably `7318cdb`, `bbd496f`, `423d07d`, `dc2a461`) and were taken over unchanged. Evidence: upstream commit history plus `sms_events.py`, `config_flow.py`, `diagnostics.py`, and the corresponding README sections. No new claim about live behavior is made.
- **HACS ZIP:** `zte_ng_router.zip` is configured as `filename` in `hacs.json` and as the build artifact in `.github/workflows/release-zip.yml`. Evidence: those files. The workflow triggers on a tag push; no tag was created in this branch.

### Not verified

- No live router test and no HACS/Home Assistant installation was performed.
- The 403/404 handling is deliberately limited to UBUS polling batches; GoForm and individual actions are unaffected by this addition.
