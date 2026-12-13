<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🔐 Shared Contracts Registry (`CONTRACTS.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CONTRACTS.es.md)

**Scope:** Single source of truth tracking all `11` cross-repo schemas/artifacts, owners, consumers, freeze states, and the `6` `v0.1.0` interoperability regressions (`R1–R6`) across the QA-11X suite.  
**Execution Queue:** [ROADMAP.md](ROADMAP.md)

---

## 📋 Master Shared Contracts Matrix

Status legend: `🟡 Pending Wave 1` · `🟠 Pending Wave 2` · `✅ Frozen` (JSON Schema published, producer & consumer tests green).

| Contract / Artifact | Owner | Consumers | Target Version | Guarded Regression | Status |
| :--- | :--- | :--- | :---: | :---: | :---: |
| `.qa-11x.json` | `qa-testing-blueprints` | All `9` sibling repos | `3` (int) | Enum `enabled\|declined\|legacy_preserved`, `tier: "enterprise"` | 🟡 Pending Wave 1 (Step 1) |
| `manifest.json` | `qa-testing-blueprints` | `website`, `lab`, `fleet-sync`, `ci-adapters` | `"1.0.0"` | `mcp_tools_catalog_sha256` + `.agents/schemas/*.schema.json` | ✅ Frozen (additive sync Step 1) |
| `pr_verdict_attestation.json` | `qa-testing-blueprints` | `hub`, `compliance-bundle`, `ui`, `ci-adapters` | `1` (int) | `R1` (`manifest_sha256: string \| null`) | 🟡 Pending Wave 1–2 (Steps 1, 7) |
| `*.sarif` (`.agents/{artifacts,.cache/sarif}`) | `qa-testing-blueprints` | `ci-adapters`, `compliance-bundle`, `hub`, `ui` | `"2.1.0"` | `R6` (4 levels, ignore `rejected`, `SEC-06`, `partialFingerprints`) | 🟡 Pending Wave 1–2 (Steps 1, 5–8) |
| `session_checkpoint.json` / `certify_state.json` / `graph.json` | `qa-testing-blueprints` | `ui`, `ci-adapters` | `"1.0"` / `2` / n/a | Read-only additive stability | ✅ Frozen |
| `diagnose-session` (`case.json` / `--json`) | `qa-testing-blueprints` | `ui` | `"1.0.0"` | `R3` (`.agents/.cache/forensics/` + `{report}` wrapper) | 🟡 Pending Wave 1–2 (Steps 1, 8) |
| EARS `*.spec.md`, CALM, SBOM | `qa-testing-blueprints` | `compliance-bundle` | EARS / CALM / CDX | `R5` (`sbom.cyclonedx.json` + `*.cdx.json`, `calm.json` + `*.calm.json`) | 🟠 Pending Wave 2 (Step 6) |
| `dist/fleet.lock.json` | `qa-11x-fleet-sync` | `hub`, `compliance-bundle`, `ci-adapters`, `core` | `"1.0"` | `R2` (`rotate → export-lock` + `hub` schema alignment) | 🟡 Pending Wave 1–2 (Steps 2, 7) |
| `ci_gate_result.json` | `qa-11x-ci-adapters` | `compliance-bundle`, `hub`, `ui` | `"1.0.0"` | Escaped Python JSON (zero raw `printf`) | 🟠 Pending Wave 2 (Step 5) |
| `bundle-manifest.json` / OSCAL / `provenance.intoto.jsonl` | `qa-11x-compliance-bundle` | `hub` (manifest only), auditors | `1` / `1.1.3` / in-toto v1 | Deterministic `mtime=0`, `0` source code | 🟠 Pending Wave 2 (Step 6) |
| `results.json` → `index.json` → `dist/leaderboard.json` | `qa-11x-lab` → `qa-11x-bench` | `bench`, `website` | `"1.2.0"` → `"1.0.0"` | `R4` (64-hex `arm_fingerprints` + `selftest_passed` + `claude\|codex\|custom`) | 🟡 Pending Wave 1–2 (Steps 3, 9) |

---

## 🛡️ Compatibility & Evolution Rules

- **Additive-Only Within Major/Minor:** Never rename, delete, or change scalar types of existing `schema_version` fields (`int` vs `str`) inside `v0.x`/`v1.x`. New contract fields must default to SemVer strings (`"1.0.0"`).
- **Producer First, Consumer Second:** Producers publish schemas and nominal/degraded fixtures in Wave 1 before Wave 2 consumers adopt them — no synchronized lockstep release day is required across all `10` repos.
- **Zero Shared Runtime Package:** Cross-repo parity is enforced via `.agents/schemas/*.schema.json`, embedded `tests/lab/` fixtures, and `qa-11x-lab` `E2E-01`/`E2E-02`, preserving pure Python 3.15 stdlib satellites (`dependencies = []`) and `< 2 MiB` UI bundles.
- **Zero Source-Code Leakage (`SEC-06`):** SARIF payloads crossing repo boundaries to `qa-11x-hub` or `qa-11x-compliance-bundle` strip `snippet`/`contextRegion`/`contents`/`rendered` and redact secrets/PII before transport and fail closed server-side.
