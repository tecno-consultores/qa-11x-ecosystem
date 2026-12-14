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
| `.qa-11x.json` | `qa-testing-blueprints` | All `9` sibling repos | `3` (int) | Enum `enabled\|declined\|legacy_preserved`, `tier: "enterprise"` | ✅ Frozen (Step 1 `5916963`) |
| `manifest.json` | `qa-testing-blueprints` | `website`, `lab`, `fleet-sync`, `ci-adapters` | `"1.0.0"` | `mcp_tools_catalog_sha256` + `5` `.agents/schemas/*.schema.json` (`310` artifacts) | ✅ Frozen (Step 1 `5916963`) |
| `pr_verdict_attestation.json` | `qa-testing-blueprints` | `hub`, `compliance-bundle`, `ui`, `ci-adapters` | `1` (int) | `R1` (`manifest_sha256: string \| null`) | 🟠 Producer Frozen (Step 1 ✅; Pending Step 7) |
| `*.sarif` (`.agents/{artifacts,.cache/sarif}`) | `qa-testing-blueprints` | `ci-adapters`, `compliance-bundle`, `hub`, `ui` | `"2.1.0"` | `R6` (4 levels, ignore `rejected`, `SEC-06`, `partialFingerprints`) | 🟠 Producer Frozen (Step 1 ✅; Pending Steps 5–8) |
| `session_checkpoint.json` / `certify_state.json` / `graph.json` | `qa-testing-blueprints` | `ui`, `ci-adapters` | `"1.0"` / `2` / n/a | Read-only additive stability | ✅ Frozen |
| `diagnose-session` (`case.json` / `--json`) | `qa-testing-blueprints` | `ui` | `"1.0.0"` | `R3` (`.agents/.cache/forensics/` + `{report}` wrapper) | 🟠 Producer Frozen (Step 1 ✅; Pending Step 8) |
| EARS `*.spec.md`, CALM, SBOM | `qa-testing-blueprints` | `compliance-bundle` | EARS / CALM / CDX | `R5` (`sbom.cyclonedx.json` + `*.cdx.json`, `calm.json` + `*.calm.json`) | 🟠 Pending Wave 2 (Step 6) |
| `dist/fleet.lock.json` | `qa-11x-fleet-sync` | `hub`, `compliance-bundle`, `ci-adapters`, `core` | `"1.0"` | `R2` (`rotate → export-lock` + `hub` schema alignment) | 🟠 Producer Frozen (Step 2 ✅ `4016951`; Pending Step 7) |
| `ci_gate_result.json` | `qa-11x-ci-adapters` | `compliance-bundle`, `hub`, `ui` | `"1.0.0"` | Escaped Python JSON (zero raw `printf`) | 🟠 Pending Wave 2 (Step 5) |
| `bundle-manifest.json` / OSCAL / `provenance.intoto.jsonl` | `qa-11x-compliance-bundle` | `hub` (manifest only), auditors | `1` / `1.1.3` / in-toto v1 | Deterministic `mtime=0`, `0` source code | 🟠 Pending Wave 2 (Step 6) |
| `results.json` → `index.json` → `dist/leaderboard.json` | `qa-11x-lab` → `qa-11x-bench` | `bench`, `website` | `"1.2.0"` → `"1.0.0"` | `R4` (64-hex `arm_fingerprints` + `selftest_passed` + `claude\|codex\|custom`) | 🟠 Producer Frozen (Step 3 ✅ `96806b7`; Pending Step 9) |

---

## 🛡️ Compatibility & Evolution Rules

- **Additive-Only Within Major/Minor:** Never rename, delete, or change scalar types of existing `schema_version` fields (`int` vs `str`) inside `v0.x`/`v1.x`. New contract fields must default to SemVer strings (`"1.0.0"`).
- **Producer First, Consumer Second:** Producers publish schemas and nominal/degraded fixtures in Wave 1 before Wave 2 consumers adopt them — no synchronized lockstep release day is required across all `10` repos.
- **Zero Shared Runtime Package:** Cross-repo parity is enforced via `.agents/schemas/*.schema.json`, embedded `tests/lab/` fixtures, and `qa-11x-lab` `E2E-01`/`E2E-02`, preserving pure Python 3.15 stdlib satellites (`dependencies = []`) and `< 2 MiB` UI bundles.
- **Zero Source-Code Leakage (`SEC-06`):** SARIF payloads crossing repo boundaries to `qa-11x-hub` or `qa-11x-compliance-bundle` strip `snippet`/`contextRegion`/`contents`/`rendered` and redact secrets/PII before transport and fail closed server-side.

---

## 🔎 Verified `v0.1.0` Root-Cause Pointers (`R1–R6`)

Code-verified interoperability mismatches captured during the initial ecosystem audit so fresh sessions can patch them directly without re-scanning all `9` repositories:

| ID | Producer File(s) | Consumer File(s) | Root Cause & Required Fix |
| :---: | :--- | :--- | :--- |
| **R1** | `qa-testing-blueprints/.agents/scripts/generate_pr_verdict.py` | `qa-11x-hub/backend/src/qa_hub/domain/attestation.py` | Producer emits `"manifest_sha256": null` in repos without `manifest.json`; Hub uses `extra="forbid"` requiring 64-hex `str` → allow `str \| None` in Hub & codify in `pr-verdict-attestation.v1.schema.json`. |
| **R2** | `qa-11x-fleet-sync/src/fleet_sync/{lockfile,rotator,cert_cache}.py` | `qa-11x-hub/backend/src/qa_hub/domain/fleet_lock.py` | `rotator.py` rewrites `fleet-manifest.json` invalidating `fleet-certification.json` (`certified: false`); Hub (`extra="forbid"`) expects `{fleet_version, generated_at_utc, images[].status}` instead of `fleet-sync` `"1.0"` schema (HTTP 422) → fix `rotator.py` re-anchor & migrate Hub (keep legacy deprecated 1 minor). |
| **R3** | `qa-testing-blueprints/mcp-server/src/cli/{commandCatalog,diagnose-session}.ts` | `qa-11x-ui/src/server/readers/forensicsReader.ts` | Producer writes `{redact, report}` to `.agents/.cache/forensics/case.json`; UI only scans `.agents/artifacts/` expecting root-level fields → add `schema_version: "1.0.0"` in core & update UI to scan `.agents/.cache/forensics/` and unwrap `{report}`. |
| **R4** | `qa-11x-lab/benchmarks/agentic/{run,isolation}.mjs` | `qa-11x-bench/src/{validator,stats,renderer}.ts` | Lab omits root `selftest_passed`/`started_at`/`arm_fingerprints`, emits `'baseline-none'` and 16-hex truncated hashes; Bench requires 64-hex and lists phantom `'gemini'` runner → upgrade Lab to `results.json` `"1.2.0"` (64-hex + root fields) & freeze `runner` to `claude \| codex \| custom`. |
| **R5** | `qa-testing-blueprints/scripts/generar-sbom-cyclonedx.sh` | `qa-11x-compliance-bundle/src/compliance_bundle/_collect_calm_supply.py` | Core emits `sbom.cyclonedx.json`; Compliance Bundle only globs `*.cdx.json` (`SBOMs=0` silently) → accept `{sbom.cyclonedx.json, *.cdx.json}` and `{calm.json, *.calm.json}`. |
| **R6** | `qa-testing-blueprints/mcp-server/src/utils/sarifFormatter.ts` | `qa-11x-hub/.../sarif.py`, `qa-11x-ui/.../sarifReader.ts`, `qa-11x-ci-adapters/core/sarif_to_ci.py`, `qa-11x-compliance-bundle/.../_collect_sarif_specs.py` | 4-way semantic divergence: Hub treats `status: "rejected"` as suppressed and calls unguarded `float()`; UI vs CI Adapters invert CVSS vs `properties.severity`; Compliance Bundle emits 5 levels (`INFO`) → emit `partialFingerprints` in core & align all `4` consumers to one 4-level precedence profile ignoring `status: "rejected"`. |
