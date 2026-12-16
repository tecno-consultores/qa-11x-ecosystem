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
| `.qa-11x.json` | `qa-testing-blueprints` | All `9` sibling repos | `3` (int) | Enum `enabled\|declined\|legacy_preserved`, `tier: "enterprise"` | ✅ Frozen (`10/10` repos enterprise) |
| `manifest.json` | `qa-testing-blueprints` | `website`, `lab`, `fleet-sync`, `ci-adapters` | `"1.0.0"` | `mcp_tools_catalog_sha256` + `7` `.agents/schemas/*.schema.json` (`313` artifacts) | ✅ Frozen (`4ea4524`) |
| `pr_verdict_attestation.json` | `qa-testing-blueprints` | `hub`, `compliance-bundle`, `ui`, `ci-adapters` | `1` (int) | `R1` (`manifest_sha256: string \| null`) + `I1` immutable root (`0` new root keys; `HTTP 422 = 0`) | ✅ Frozen (`4ea4524`, `ba80b13`) |
| `*.sarif` (`.agents/{artifacts,.cache/sarif}`) | `qa-testing-blueprints` | `ci-adapters`, `compliance-bundle`, `hub`, `ui` | `"2.1.0"` | `R6` (4 levels, ignore `rejected`, `SEC-06`, `partialFingerprints`) | ✅ Frozen (Steps 1, 5–8 verified) |
| `session_checkpoint.json` / `certify_state.json` / `graph.json` | `qa-testing-blueprints` | `ui`, `ci-adapters` | `"1.0"` / `2` / n/a | Read-only additive stability | ✅ Frozen |
| `diagnose-session` (`case.json` / `--json`) | `qa-testing-blueprints` | `ui` | `"1.0.0"` | `R3` (`.agents/.cache/forensics/` + `{report}` wrapper) | ✅ Frozen (Steps 1, 8 `6d8840d`) |
| EARS `*.spec.md`, CALM, SBOM | `qa-testing-blueprints` | `compliance-bundle` | EARS / CALM / CDX | `R5` (`sbom.cyclonedx.json` + `*.cdx.json`, `calm.json` + `*.calm.json`) | ✅ Frozen (Step 6 `a8bf714`) |
| `dist/fleet.lock.json` (+ `.sha256`/`.hmac`) | `qa-11x-fleet-sync` | `hub`, `compliance-bundle`, `ci-adapters`, `core` (`doctor --fleet-lock`) | `"1.0"` (`35` imgs) | `R2` (`rotate → export-lock`, live Hub digests, `.sha256`/HMAC sidecars & M44 `doctor --fleet-lock`) | ✅ Frozen `v1.0.0` (`e8c80fd`, `a364157`, `988cc6e`) |
| `ci_gate_result.json` (+ `schemas/*.v1*.schema.json`) | `qa-11x-ci-adapters` | `compliance-bundle`, `hub`, `ui` | `"1.0.0"` | Escaped Python JSON + `4` frozen Draft 2020-12 schemas (GitLab/Bitbucket/gate) | ✅ Frozen `v1.0.0` (`72451ff`, `988cc6e`) |
| `bundle-manifest.json` / OSCAL / `provenance.intoto.jsonl` | `qa-11x-compliance-bundle` | `hub` (manifest only), auditors | `1` / `1.1.3` / in-toto v1 | Deterministic `mtime=0`, `0` source code, `3` frozen Draft 2020-12 `schemas/` + opt-in `--frameworks` | ✅ Frozen `v1.1.0` (`c002514`, `0c0e6e7`) |
| `results.json` → `index.json` → `dist/leaderboard.json` | `qa-11x-lab` → `qa-11x-bench` | `bench`, `website` | `"1.2.0"` → `"1.0.0"` | `R4` (64-hex `arm_fingerprints` + `selftest_passed` + `claude\|codex\|custom` + `2` frozen `schemas/`) | ✅ Frozen `v1.0.0` (`235989a`, `988cc6e`, `c8838eb`) |

> **Step 12 `v1.0.0` Frozen Satellite API & Plugin Contracts (Certified in `qa-11x-lab` `988cc6e`):**
> - **`qa-11x-hub` (`d9deebb`, `v1.0.0`):** Frozen `docs/schemas/openapi-v1.json` (`16` paths, `32` schemas), tenant-scoped `FORCE RLS` WORM checkpoint `GET /api/v1/audit-log/checkpoint` (`schema_version: "1.0.0"`), and live multi-arch (`linux/amd64,linux/arm64`) Docker Hub images `sinfallas/qa-11x-hub-api:1.0.0` (`sha256:771235798ae6dbb94f2740a26151ed2b8bf9d8de9eb476088453b26a68934492`) and `sinfallas/qa-11x-hub-web:1.0.0` (`sha256:6c09185cd44f1fef37a17e0a6bb0e035770649c934d69ab62f410d655340a969`).
> - **`qa-11x-ui` (`2c67aac`, `v1.0.0`):** Frozen Draft 2020-12 `schemas/sep1865-server-contract.v1.schema.json` and `schemas/antigravity-plugin.v1.schema.json` (`589.13 kB < 2 MiB`, strictly `1` model tool `open_qa11x_studio`, `5` `app_*` loaders, empty `_meta.ui.csp`).

---

## 🧩 Planned Additive Contract Extensions (`Waves 4–5`, `v1.1.0–v1.2.0`)

All planned post-`v1.0.0` extensions are strictly **additive and backward-compatible** with the `11/11` Frozen `v1.0.0` contracts above:

| Planned Extension | Owner | Consumers | Target Wave | Status & Compatibility Guarantee |
| :--- | :--- | :--- | :---: | :--- |
| `.agents/schemas/sarif-baseline.schema.json` (`"1.0"`) | `qa-testing-blueprints` | `certify`, `qa-11x-lab`, `qa-11x-ui` | Wave 4 (`Step 14`) | **✅ Frozen (`7648527`, `0c0e6e7`):** Opt-in `.agents/sarif-baseline.json`; TTL `<= 90d`, ratchet `--prune`, fail-closed ban on `CRITICAL`/`SEC-03`/`SEC-04`/`SEC-06`/`SEC-10`. |
| `.agents/schemas/mutation-summary.v1.schema.json` (`"1.0"`) → `ci_gate_result.json` (`Step 20`) | `qa-testing-blueprints` / `qa-11x-ci-adapters` | `qa-11x-hub`, `qa-11x-ui` | Wave 4 (`Step 15`) → Wave 5 (`Step 20`) | **✅ Frozen in Core (`94c1407`, `9872e46`, `c6635da`):** Dedicated `.agents/.cache/mutation_summary.json` (`"1.0"`, placed under `.agents/.cache/` outside `.agents/artifacts/` per `I8` + excluded in `qa-11x-ui` `forensicsReader.ts`); `pr_verdict_attestation.json` v1 root remains `100%` immutable (`I1`, `HTTP 422 = 0`). Propagation of `mutation_msi_pct`/`mutation_mode` in `ci_gate_result.json` executes in Wave 5 Step 20 (Consumer-First: Hub → Schema → Producer). |
| Multi-framework OSCAL props (`--frameworks iso27001,soc2,eu-cra,dora\|all`) | `qa-11x-compliance-bundle` | Auditors, `qa-11x-website` | Wave 4 (`Step 16`) | **✅ Frozen `v1.1.0` (`c002514`, `92e7c0e`):** Default `--frameworks stig,asvs` preserves `v1.0.0` bit-for-bit output; links shipped OpenVEX (`v0.2.0`) to `EU-CRA`/`ISO 27001 A.8.8`. |
| New SARIF `2.1.0` producers (`squawk-migrations.sarif`, `opengrep.sarif`) | `qa-testing-blueprints` | `ci-adapters`, `compliance-bundle`, `hub`, `ui` | Wave 5 (`Steps 17–18`) | ⏳ Queued Wave 5: Mandatory `I4` SARIF `2.1.0` sanitizer (strip `snippet`/`contextRegion`/`contents`/`rendered`, normalize relative POSIX URIs, inject 64-hex `partialFingerprints.primaryLocationLineHash`, 4-level `R6`, `SEC-06` redact) before writing `.agents/.cache/sarif/`. |
| Offline `Cosign` detached sidecar (`.cosign.bundle`, `--tlog-upload=false`) | `qa-testing-blueprints` / `compliance-bundle` / `fleet-sync` | `qa-11x-hub`, auditors, sister `ops-11x` | Wave 5 (`Step 19`) | ⏳ Queued Wave 5 (`I1`): Detached `.cosign.bundle` sidecars ONLY (never mutating `pr_verdict_attestation.json` or `fleet.lock.json` roots) alongside HMAC-SHA256 `v1`; `0` SaaS/Rekor dependency. |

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
