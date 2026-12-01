# Release Notes 2026.11.6

[English](RELEASE_NOTES.md) · [Deutsch](RELEASE_NOTES.de.md)

This fork release clears the backlog to upstream and is published as tag `2026.11.6` with a GitHub release and HACS ZIP. There was no force-push and no change to existing tags or to upstream.

## Contents

- **Upstream 2026.11.5 merged:** Nine missing commits up to `830b1fb` were merged normally; the fork's sponsoring commit is preserved (merge commit `2f681be`).
- **SMS privacy / reauth / redacted diagnostics:** Already present upstream (`7318cdb`, `bbd496f`, `423d07d`, `dc2a461`) and taken over unchanged. Not a fork-specific change.
- **Complete polling errors on 403/404:** Upstream has no handling for this. The fork adds `ZtePollingError` for UBUS polling batches and tests it offline; no live evidence.
- **Version 2026.11.6:** Set in the manifest; documentation, issue tracker, and codeowners point to `Ebenhoeh80`.
- **HACS ZIP `zte_ng_router.zip`:** Configured in `hacs.json` and `.github/workflows/release-zip.yml`. The workflow builds the ZIP on a tag push; this branch contains no tag.

## Documentation

- [README (DE)](README.de.md) · [README (EN)](README.md)
- [Changelog (DE)](CHANGELOG.md) · [Changelog (EN)](CHANGELOG.en.md)

## Known limits

Offline checks only. No live router test and no installation in Home Assistant or HACS. The 403/404 handling applies only to UBUS polling batches.
