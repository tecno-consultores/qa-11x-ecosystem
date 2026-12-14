<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Changelog — `qa-11x-ecosystem` (Global Suite Ledger)

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CHANGELOG.es.md)

This file tracks **ecosystem-wide milestones, wave completions, cross-repo contract freezes, and governance changes** across the `10` repositories of the QA-11X suite. Detailed per-repository changes remain in each repository's own `CHANGELOG.{md,es.md}`.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this repository adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **Wave 1 (`Milestone 1`, Steps 1–4) Graduated (Offline Certified via Serialized Rule Zero Docker, unlocking Wave 2):**
  - **Step 1 — `qa-testing-blueprints` (`5916963`, Milestone 43 graduated):** Approved `m43-cross-repo-contracts.spec.md`, published `5` Draft 2020-12 JSON Schemas in `.agents/schemas/` tracked in `manifest.json` (`310` SHA-256 artifacts, `20/20` MCP tools & `_budgets.py` preserved), added additive `schema_version: "1.0.0"` to `diagnose-session` (`case.json` & `--json`), emitted deterministic SARIF 2.1.0 `partialFingerprints.primaryLocationLineHash`, and verified Vitest (`75/75`, `1047/1047`), Pytest (`460/460`, `99.25%`), BATS (`147/147`), `run-lab.sh all`, and `certify_task_completion.sh`.
  - **Step 2 — `qa-11x-fleet-sync` (`4016951`, Milestone 1 `90%` offline complete):** Approved `v020-fleet-lock-and-enterprise.spec.md`, fixed `R2` post-`rotate --apply` certification re-anchoring (`fleet.lock.json` `"1.0"`), extracted stdlib `oci_transport.py` with cross-host `Authorization` stripping and private/link-local SSRF guards, refactored to XDG cache + external `--manifest` + `readlink -f`, shipped `tests/lab/` (`0.03s` offline Zero-Footprint), `92/92` Pytest (`99.42%`), `10/10` BATS (`99.19%` kcov), `mutmut` `82.04%` MSI, FINOS CALM, and `tier: "enterprise"`. *(Live online multi-repo rotation remains manual operator step.)*
  - **Step 3 — `qa-11x-lab` (`96806b7`, Milestone 1 graduated):** Approved `v020-rule-zero-and-results-v12.spec.md`, eliminated `100%` of `/var/run/docker.sock` mounts (`graphs`/`images` sequentially host-orchestrated), pinned `@sha256:` defaults (`11/11` shebang scripts `100755`), upgraded `benchmarks/agentic/` to `results.json` `"1.2.0"` with 64-hex `arm_fingerprints` & frozen `claude|codex|custom` (`R4`), added FINOS CALM, upgraded to `tier: "enterprise"`, created full EN canonical + 1:1 ES governance mirrors, and passed `run-lab.sh all` (`22/22`), `benchmark-selftest` (`12/12`), `graphs`, and `images` (`6/6`).
  - **Step 4 — `qa-11x-website` (`bf9f957`, Milestone 2 `80%` offline complete):** Approved `m2-enterprise-hygiene.spec.md`, restored `100755/+x` on all `23` mode-regressed scripts (`QA-GIT-MODE-01`) preserving `.agents/scripts/`, rotated `@sha256:` digests (`base-node-ionic:26`, `base-python-uv:3.15`, `playwright:v1.65.2-noble` + `chrome-linux*/chrome`, `karatelabs:2.1.4`, non-root `nginxinc/nginx-unprivileged:1.27-alpine` on port `8080`), synced `upstream-snapshot.json` to `3.20.1` (`310` manifest artifacts), added read-only `.github/workflows/ci.yml` (`QA-GIT-GATE-01`), FINOS CALM, `tier: "enterprise"`, missing bilingual docs, and passed `QA_OFFLINE=1` Vitest (`73/73`, `100%` lines / `97.01%` branch), Playwright (`23/23`), LHCI, Karate (`3/3`), Stryker (`84.52%` MSI), BATS (`9/9`), and `certify_task_completion.sh` (`10/10`). *(Live Cloudflare Pages cutover remains manual operator step.)*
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
