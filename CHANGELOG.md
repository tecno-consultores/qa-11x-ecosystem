<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Changelog — `qa-11x-ecosystem` (Global Suite Ledger)

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CHANGELOG.es.md)

This file tracks **ecosystem-wide milestones, wave completions, cross-repo contract freezes, and governance changes** across the `10` repositories of the QA-11X suite. Detailed per-repository changes remain in each repository's own `CHANGELOG.{md,es.md}`.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this repository adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Completed 10/10 suite coverage of bilingual community governance files (`CONTRIBUTING.{md,es.md}` and `CODE_OF_CONDUCT.{md,es.md}`) across the remaining 8 repositories (`qa-11x-bench`, `qa-11x-ci-adapters`, `qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, `qa-11x-hub`, `qa-11x-ui`, `qa-11x-lab`, `qa-11x-website`).
- Added bilingual community governance files [`CONTRIBUTING.md`](CONTRIBUTING.md) / [`CONTRIBUTING.es.md`](CONTRIBUTING.es.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) / [`CODE_OF_CONDUCT.es.md`](CODE_OF_CONDUCT.es.md) tailored to the `DOCS_ONLY` Control Plane.
- Approved cross-repo EARS specification [`docs/specs/ecosystem/wave1-shared-contracts.spec.md`](docs/specs/ecosystem/wave1-shared-contracts.spec.md) (`SPEC-ECOSYSTEM-WAVE1-SHARED-CONTRACTS`, `REQ-001..REQ-012`, `Status: APPROVED`) fixing all `A <-> B` contracts (`R1–R6`), Rule Zero isolation, QA-11X test/coverage/mutation thresholds, embedded/E2E labs, bilingual docs parity, and `QA-GIT-GATE-01` sovereignty.

### Fixed
- Replaced hardcoded local host paths in `AGENTS.md`, `ROADMAP.md`, and `ROADMAP.es.md` with `<workspace-root>/qa-11x-ecosystem` to enforce `SECURITY.md` (`SEC-06`) host-path hygiene.

## [0.1.0] - 2026-12-13

### Added
- **Global Control Plane Bootstrap (`AGENTS.md`, `.qa-11x.json`, `README.{md,es.md}`, `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `SECURITY.{md,es.md}`, `TESTING.{md,es.md}`, `docs/specs/ecosystem/README.{md,es.md}`):**
  - Established `tecno-consultores/qa-11x-ecosystem` as the dedicated `tier: "enterprise"` Control Plane separating global coordination from the core engine (`qa-testing-blueprints`), end-user unified portal (`qa-11x-website`), and E2E testbed (`qa-11x-lab`).
  - Documented the baseline ecosystem inventory (`qa-11x` `v3.20.1`, `qa-11x-website` `v1.1.0`, `qa-11x-lab`, and the `6` `v0.1.0` satellites: `qa-11x-fleet-sync`, `qa-11x-ci-adapters`, `qa-11x-compliance-bundle`, `qa-11x-hub`, `qa-11x-ui`, `qa-11x-bench`).
  - Codified the acyclic 12-step execution plan (`Wave 1 → Wave 2 → Wave 3`), the `11`-contract Shared Contracts Registry (`R1–R6`), Just-In-Time EARS specification policy, enterprise bilingual parity (`10/10` repos), and local distribution channels (`npmjs` + MCP Registry, Docker Hub multi-arch, Git CI templates, and `Architecture: all` `.deb` packages under `QA-GIT-GATE-01`).
