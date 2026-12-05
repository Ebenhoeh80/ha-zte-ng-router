# Security Policy

[English](SECURITY.md) · [Deutsch](SECURITY.de.md)

## Supported versions

Security fixes are provided for the latest published release of the integration.
Please update to the newest version before reporting an issue.

## Reporting a vulnerability

Please **do not** open a public issue for a security problem.

Use GitHub's private vulnerability reporting:

<https://github.com/Ebenhoeh80/ha-zte-ng-router/security/advisories/new>

Include:

- a description of the issue and its impact,
- the affected file or component (for example the config flow, the HTTP client, diagnostics or the coordinator),
- step-by-step reproduction instructions,
- the integration version and the Home Assistant version,
- any proof-of-concept code or logs with secrets removed.

Never include router admin passwords, Wi-Fi keys, SMS contents, serial numbers, IMEIs or
public IP addresses in an issue, pull request or public advisory draft. Diagnostics
downloads are redacted, but check them before attaching.

## What to expect

- Acknowledgement within 7 days.
- An assessment and, where confirmed, a fix in a patch release.
- Credit in the advisory and changelog if you want to be named.

## Scope

In scope:

- the integration code in `custom_components/zte_ng_router/`,
- authentication and credential handling,
- the HTTP/HTTPS client and TLS verification,
- diagnostics and log redaction,
- the GitHub workflows and release process in this repository.

Out of scope:

- vulnerabilities in the router firmware itself (report those to the vendor),
- Home Assistant Core vulnerabilities,
- issues that require physical access to the router or an already compromised Home Assistant instance.
