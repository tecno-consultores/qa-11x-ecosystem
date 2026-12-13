<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Security Policy (`SECURITY.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](SECURITY.es.md)

## Scope & Security Posture

`qa-11x-ecosystem` is a strictly **documentation and governance (`DOCS_ONLY`)** repository containing zero runtime application code, zero credentials, and zero deployment automation.

- **Local Sovereignty (`QA-GIT-GATE-01`):** No CI workflow may run deployments, package publishing, or automated `git push`.
- **Zero Secrets (`SEC-06`):** Real API tokens, signing keys, host paths, or customer data must never be committed here.
- **Supply-Chain Integrity:** All distribution channels documented in [README.md](README.md) enforce pinned digests (`@sha256:` / SHA-40) or cryptographic checksums (`SHA256SUMS`); remote `curl | bash` installers are permanently prohibited.

## Reporting a Vulnerability

If you discover a security flaw affecting cross-repo contracts or any repository in the QA-11X suite, report it privately via GitHub Security Advisories on the affected `tecno-consultores/*` repository or contact the maintainers directly rather than opening a public issue with exploit details.
