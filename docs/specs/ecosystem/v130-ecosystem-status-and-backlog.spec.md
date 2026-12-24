<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# SPEC-ECOSYSTEM-V130-BACKLOG-AND-STATUS — Post-Wave-6 Backlog Capabilities & Read-Only Ecosystem Monitor

- **Spec ID:** `SPEC-ECOSYSTEM-V130-BACKLOG-AND-STATUS`
- **Status:** `APPROVED`
- **Owner:** `qa-11x-ecosystem`
- **Scope:** `qa-testing-blueprints`, `qa-11x-ui`, `qa-11x-lab`, `qa-11x-bench`, `qa-11x-ci-adapters`, `qa-11x-fleet-sync`, `qa-11x-hub`, `qa-11x-ecosystem`
- **Date:** `2026-12-24`

## EARS Requirements

### REQ-001 — Additive Zero-Source SARIF `codeFlows`/`threadFlows` End-to-End
**WHEN** a SARIF `2.1.0` producer emits `codeFlows`/`threadFlows` in `qa-testing-blueprints`, **THE SYSTEM SHALL** sanitize them in `_sarif_sanitizer.py` (`MAX_CODE_FLOWS=5`, `MAX_THREAD_FLOWS=3`, `MAX_THREAD_FLOW_LOCATIONS=32`, `SEC-PATH-01` relative POSIX URIs, `SEC-06` secret redaction, zero `snippet`/`contextRegion`/`contents`/`rendered` keys) and **THE SYSTEM SHALL** render them accessibly in `qa-11x-ui` (`SarifPanel.vue`) via native `<details>`/`<summary>` + `<ol>` with `0` Axe WCAG 2.1 AA violations and `< 2 MiB` total bundle size.

### REQ-002 — Native `gemini` Benchmark Driver & Extended Offline Statistics
**WHEN** a user invokes `qa-11x-lab` agentic benchmarks with `--runner gemini`, `--bootstrap-resamples 10000`, `--prng pcg32`, `--stats-extended`, or `--export-inspect-jsonl`, **THE SYSTEM SHALL** enforce strict baseline isolation (`GEMINI_CLI_HOME`, zero `.gemini/settings.json` on baseline arms), compute deterministic 64-bit `PCG32` bootstrap / exact McNemar / Holm-Bonferroni statistics, export sanitized Inspect AI JSONL (`SEC-PATH-01`/`SEC-06`), and **THE SYSTEM SHALL** accept `"gemini"` additively in `qa-11x-bench` frozen `1.0.0` schemas (`R4` parity).

### REQ-003 — GitLab SAST `15.2.5` & Verification-Only Jenkins/CircleCI/Buildkite Adapters
**WHEN** `qa-11x-ci-adapters` generates GitLab SAST reports or validates CI templates, **THE SYSTEM SHALL** emit schema version `"15.2.5"` by default, support Verification-Only templates (`jenkins/Jenkinsfile.qa-11x`, `circleci/qa-11x-gate.yml`, `buildkite/qa-11x-gate.yml`), auto-detect those providers in `qa-11x-ci-runner.sh`, and validate them statically in `validate_adapters.py` without introducing any deploy/push jobs (`QA-GIT-GATE-01`).

### REQ-004 — Offline Trivy Air-Gap, `audit-sources`, Strict Drift & Markdown Rotation Reports
**WHEN** an operator invokes `qa-11x-fleet-sync`, **THE SYSTEM SHALL** support `--trivy-cache-dir`, `--offline-trivy-db`, and `--image-tarball` in `verify-contracts`, read-only `audit-sources --docker-qa-dir <path> [--include-matrix] [--json]` (`SEC-PATH-01`), and `rotate --strict` (exit code `10` on dry-run drift) plus `--report-md <path>` (`SEC-06` safe) while preserving `0` runtime dependencies and manifest parity in `packaging/deb-payloads/qa-11x-fleet-sync/MANIFEST.json`.

### REQ-005 — Manual Launchpad.net Payload for `qa-11x-hub-ingest`
**WHEN** packaging the optional client-only `qa-11x-hub-ingest` wrapper from `qa-11x-hub`, **THE SYSTEM SHALL** provide a verified `packaging/deb-payloads/qa-11x-hub-ingest/MANIFEST.json` (`policy: "manual-launchpad-ppa-only"`, `architecture: "all"`, `/usr/bin/qa-11x-hub-ingest` symlink, `0` AI-built `.deb` artifacts) tested offline via Pytest and BATS `readlink -f`.

### REQ-006 — Read-Only Offline Ecosystem Status Monitor
**WHEN** an operator runs `scripts/ecosystem-status.py` inside `qa-11x-ecosystem` ephemeral non-root Docker (`make qa-status`, `--network none`, `:ro`), **THE SYSTEM SHALL** inspect sibling QA-11X repositories strictly read-only, verify `.qa-11x.json` v3, living `ROADMAP.md` invariants, `llms.txt <= 4096 B` / `AGENTS.md <= 8192 B` token budgets, and `QA-LAB-11X-STD` presence, and emit compact ANSI-free JSON (`<= 2 KB` on PASS) or tabular summary with exit code `0` on full compliance and non-zero on violations.

## Acceptance Criteria
- All `8` modified repositories pass their Rule Zero Docker lint, strict typecheck, unit/BATS/Playwright, and `QA-LAB-11X-STD` offline laboratory checks.
- Cross-repo `qa-11x-lab/harness/run-lab.sh ecosystem` passes (`E2E-01` + `E2E-02`) with zero regressions on `R1–R6` and zero mutations to `20/20` canonical MCP tools.
- `scripts/ecosystem-status.py --workspace /workspace --json` executes offline against the sibling QA-11X workspace with `ok: true` and `0` violations.
