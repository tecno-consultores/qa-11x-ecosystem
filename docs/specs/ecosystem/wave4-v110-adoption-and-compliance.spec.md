<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Ecosystem Spec: Wave 4 (`v1.1.0`, Steps 13–16) — Public Benchmarks, Brownfield SARIF Baseline, Graphify AST Incremental Mutation & Multi-Framework OSCAL

- **Spec-ID:** SPEC-ECOSYSTEM-WAVE4-V110
- **Status:** APPROVED
- **Origin:** FORWARD
- **Scope:** `qa-11x-ecosystem/`, `qa-testing-blueprints/.agents/schemas/`, `qa-testing-blueprints/.agents/scripts/`, `qa-testing-blueprints/mcp-server/src/`, `qa-11x-compliance-bundle/src/compliance_bundle/`, `qa-11x-compliance-bundle/schemas/`, `qa-11x-lab/harness/`, `qa-11x-lab/benchmarks/agentic/`, `qa-11x-bench/results/`, `qa-11x-website/src/`
- **Updated:** 2026-12-16

> **Cross-References:** Implements **Milestone 4 (`Wave 4 / v1.1.0`, Steps 13–16)** of [`qa-11x-ecosystem/ROADMAP.md`](../../../ROADMAP.md), extending the `11/11` frozen `v1.0.0` contracts in [`CONTRACTS.md`](../../../CONTRACTS.md) additively and coordinating [`m45-sarif-brownfield-baseline.spec.md`](../../../../qa-testing-blueprints/docs/specs/features/m45-sarif-brownfield-baseline.spec.md), [`m46-ast-incremental-mutation.spec.md`](../../../../qa-testing-blueprints/docs/specs/features/m46-ast-incremental-mutation.spec.md), and [`v110-multi-framework-oscal.spec.md`](../../../../qa-11x-compliance-bundle/docs/specs/features/v110-multi-framework-oscal.spec.md).

---

## 1. Requirements (EARS)

- **REQ-001** `[MUST]` (`Event-driven` + `Unwanted`): WHEN **Step 13 (`4.1`)** executes the operator-approved live opt-in benchmark study (`--suite extended`, `N=12` tasks, `runs=5`, `AB`/`BA` counterbalanced, fixed `--seed`) using `1` confirmed frontier harness/model in `qa-11x-lab`, THE SYSTEM SHALL pass `--selftest` (`12/12` tasks) before invoking any live runner, ingest the resulting `results.json` (`schema_version: "1.2.0"`) cryptographically via `qa-11x-bench/scripts/bench.sh ingest`, rebuild `dist/leaderboard.json` (`schema_version: "1.0.0"`) with `verify-leaderboard` PASS and `0` low-sample warnings (`LOW_RUNS_PER_TASK` / `CORE_SUITE_SMALL_N`), and synchronize `qa-11x-website` offline via `scripts/sync-leaderboard.mjs` verifying `index_sha256` with `0` runtime `fetch()` calls onto `/benchmarks/` and `/es/benchmarks/`; IF `--selftest` fails, any `results.json` digest or `arm_fingerprints` check fails, fabricated runs are injected, or `index_sha256` verification diverges THEN ingestion and website build SHALL fail closed (`rc != 0`).
- **REQ-002** `[MUST]` (`Event-driven` + `Unwanted`): WHEN **Step 14 (`4.2`)** delivers Milestone 45 in `qa-testing-blueprints`, THE SYSTEM SHALL publish additive `.agents/schemas/sarif-baseline.schema.json` (`schema_version: "1.0"`) and enforce `.agents/sarif-baseline.json` matching by SARIF `2.1.0` `partialFingerprints` with mandatory TTL (`<= 90` days), `owner`, `reason`, automatic ratchet pruning when findings resolve, and fail-closed rejection of any attempt to baseline `CRITICAL` findings or secret rules (`SEC-03`, `SEC-04`, `SEC-06`, `SEC-10`), certified in `qa-11x-lab` while preserving `20/20` canonical MCP tools and all `_budgets.py` limits; IF an entry expires (`QA-BASELINE-EXPIRED`), targets a forbidden severity/rule, or escapes `SEC-PATH-01` THEN baseline validation and certification SHALL fail closed (`rc != 0`).
- **REQ-003** `[MUST]` (`Event-driven` + `Unwanted`): WHEN **Step 15 (`4.3`)** delivers Milestone 46 in `qa-testing-blueprints`, THE SYSTEM SHALL extend `.agents/scripts/select_tests_by_blast_radius.py` with `--emit-mutation-targets` scoping local/PR mutation (`MSI >= 80%`) to `git diff` plus 1-hop direct callers in `graphify-out/graph.json` across mutator blueprints (`Stryker`, `Mutmut`, `PITest`, `cargo-mutants`, `gremlins`, `Stryker.NET`), auto-escalating fail-closed to `mode: "full"` when direct callers reach `>= MODERATE_BLAST_CALLERS_THRESHOLD (5)`, security/auth/RLS/critical paths change, `graph.json` is absent/corrupt, or the branch matches `main`/`release/*`, and adding strictly optional `mutation_msi_pct` (`0..100`) and `mutation_mode` (`full | incremental`) fields to `pr-verdict-attestation.v1.schema.json` omitted whenever mutation telemetry is absent so `qa-11x-hub` `v1.0.0` (`extra="forbid"`) and `E2E-01` keep `100%` backward compatibility; IF `_budgets.py` thresholds are mutated or an existing `v1.0.0` consumer fails validation THEN `make qa-all` and `run-lab.sh ecosystem` SHALL fail closed (`rc != 0`).
- **REQ-004** `[MUST]` (`Event-driven` + `Unwanted`): WHEN **Step 16 (`4.4`)** delivers `qa-11x-compliance-bundle` `v1.1.0`, THE SYSTEM SHALL extend `src/compliance_bundle/control_catalog.py` using pure Python 3.15 stdlib (`dependencies = []`, `CC <= 5`, `mypy --strict`) with opt-in `--frameworks` (`stig,asvs` default; supporting `iso27001`, `soc2`, `eu-cra`, `dora`, `all`) projected into NIST OSCAL `1.1.3` `props` and `traceability-matrix.{json,csv}` (linking shipped OpenVEX `v0.2.0` statements to `EU-CRA` and `ISO-27001 A.8.8` controls when enabled) while preserving bit-for-bit `v1.0.0` byte determinism under the default `--frameworks stig,asvs`; IF default output differs by `>= 1` byte from `v1.0.0`, an unknown framework token is supplied, any runtime dependency is added, or source snippets leak (`SEC-06`) THEN `make qa-all` and `make qa-lab` SHALL fail closed (`rc != 0`).
- **REQ-005** `[MUST]` (`Ubiquitous` + `Unwanted`): THE SYSTEM SHALL preserve across all touched Wave 4 repositories: `20/20` canonical MCP tools (`mcp_tools_catalog_sha256` unchanged), `0` changes to `_budgets.py` constants, strict additive contract evolution (`0` scalar type changes on existing `schema_version` fields), serialized Rule Zero non-root ephemeral Docker (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none`, `--cap-drop=ALL`, `0` `/var/run/docker.sock`), `QA-TEST-SYNC-01` (`>= 95%` coverage), `0` touches to sibling `ops-11x`, and `100%` local sovereignty (`QA-GIT-GATE-01`: certified local `git commit` only, never automatic `git push`, `npm publish`, or `docker push`); IF any invariant or Rule Zero constraint is breached THEN certification SHALL block commit (`rc != 0`).
- **REQ-006** `[MUST]` (`Ubiquitous` + `Unwanted`): THE SYSTEM SHALL synchronize end-user and architectural documentation for Steps `13–16` onto `qa-11x-website` in both English (`/` canonical) and Spanish (`/es/` mirror) preserving `0` `<form>`, `0` `v-html`, `0` runtime `fetch()`, and `0` WCAG 2.1/2.2 AA violations, and close Wave 4 (`16/20` total steps) in `qa-11x-ecosystem` (`ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `CHANGELOG.{md,es.md}`, `docs/specs/ecosystem/README.{md,es.md}`) verified offline inside pinned non-root Docker via `verify_roadmap_consistency.py --workspace . --require-living-roadmap`; IF bilingual parity fails or any Wave 4 step lacks passing verification evidence THEN Wave 4 closure SHALL fail closed (`rc != 0`).

---

## 2. Out of Scope (Anti-YAGNI)

- Wave 5 (`v1.2.0`, Steps `17–20`: `Squawk` PG17 Gate 7, `OpenGrep` `sinfallas/base-sast-opengrep`, offline `Cosign` signing, and `qa-11x-hub` trend analytics / Alembic migration) — queued strictly after Wave 4 exit gates pass.
- Re-implementing OpenVEX `v0.2.0` (`scripts/auditar-infra.sh` and `qa-11x-compliance-bundle/_collect_vex_ci.py` already shipped in `v1.0.0`).
- Adding any canonical MCP tool beyond `20` or modifying any constant inside `.agents/scripts/_budgets.py`.
- Touching `/home/sinfallas/Dropbox/git/tecno-consultores/ops-11x`.
- Automated `git push`, `npm publish`, `docker push`, or Cloudflare Pages deployment (`QA-GIT-GATE-01`).

---

## 3. Contracts & Behavioral Invariants

- **Additive Wave 4 Contract Extensions (Tracked in `qa-11x-ecosystem/CONTRACTS.md`):**
  1. `.agents/schemas/sarif-baseline.schema.json` (`schema_version: "1.0"`, Draft 2020-12, `additionalProperties: false`).
  2. Optional `mutation_msi_pct` (`number`, `0..100`) and `mutation_mode` (`"full" | "incremental"`) in `pr-verdict-attestation.v1.schema.json` (omitted when absent to preserve `qa-11x-hub` `v1.0.0` `extra="forbid"` compatibility).
  3. Opt-in `--frameworks` multi-framework OSCAL `1.1.3` `props` + optional `traceability-matrix.v1.schema.json` fields (omitted under default `stig,asvs` for `v1.0.0` bit-for-bit determinism).
  4. First published non-Virgin `results/index.json` -> `dist/leaderboard.json` (`schema_version: "1.0.0"`) dataset (`N=12, runs=5`) verified offline via `index_sha256`.
- **Serialization Law:** Offline Steps `16`, `14`, and `15` may author code across disjoint repos concurrently if approved, but every Docker verification step executes strictly serialized (`QA_MAX_CONCURRENT_CONTAINERS=1`).

---

## 4. Conformance Matrix

| REQ-ID | Priority | Status | Implementation | Verification Test | Notes |
| :--- | :---: | :---: | :--- | :--- | :--- |
| REQ-001 | MUST | PENDING | `TBD` | `TBD` | Step 13 live opt-in benchmark (`--suite extended`, `N=12`, `runs=5`) gated on operator runner/model confirmation |
| REQ-002 | MUST | PASS | `qa-testing-blueprints@7648527` (`m45-sarif-brownfield-baseline.spec.md`, `.agents/schemas/sarif-baseline.schema.json`, `sarif_baseline.py`, `sarifBaseline.ts`, `sarifIngester.ts`) | `qa-testing-blueprints` (`test_sarif_baseline.unit.py`, `sarif-baseline.unit.ts`, BATS 150/150, Karate #72), `qa-11x-lab@0c0e6e7` (`cli:m45-sarif-brownfield-baseline`) | Step 14 certified offline (`100%` diff-cov, `20/20` MCP tools) |
| REQ-003 | MUST | PASS | `qa-testing-blueprints@7648527` (`m46-ast-incremental-mutation.spec.md`, `select_tests_by_blast_radius.py`, `generate_pr_verdict.py`, `pr-verdict-attestation.v1.schema.json`, 9 `Makefile.example`) | `qa-testing-blueprints` (`test_ast_incremental_mutation.unit.py`, `test_governance_scripts.py`, BATS 150/150, Karate #73), `qa-11x-lab@0c0e6e7` (`cli:m46-ast-incremental-mutation` + `E2E-01`/`E2E-02`) | Step 15 certified offline (`_budgets.py` untouched, `qa-11x-hub v1.0.0` 100% compat) |
| REQ-004 | MUST | PASS | `qa-11x-compliance-bundle@c002514` (`v110-multi-framework-oscal.spec.md`, `control_catalog.py`, `oscal_builder.py`, `_oscal_vex.py`, `traceability.py`, `report.py`, `cli.py`) | `qa-11x-compliance-bundle` (`59/59` Pytest `98.34%`, `7/7` BATS `100%` kcov, `mutmut 87.44%` MSI, `verify_lab.py`), `qa-11x-lab@0c0e6e7` (`E2E-01` Stage 4 bit-identical) | Step 16 `v1.1.0` certified offline (`0` deps, bit-for-bit `v1.0.0` default) |
| REQ-005 | MUST | PASS | `qa-11x-compliance-bundle@c002514`, `qa-testing-blueprints@7648527`, `qa-11x-lab@0c0e6e7`, `qa-11x-website@7a823fe` | `certify_task_completion.sh`, `run-lab.sh all` + `ecosystem` (`16s`, `9/9` Zero-Footprint), `QA-GIT-GATE-01` | `20/20` MCP tools, `_budgets.py`, `0` touches to `ops-11x`, local commits only |
| REQ-006 | MUST | PENDING | `qa-11x-website@7a823fe` (`Steps 14–16` EN/ES mirrored, `312` SHA-256 artifacts), `qa-11x-ecosystem` (`3/4` Wave 4 updated) | `qa-11x-website` (Vitest `90/90`, SSG `62` routes, Playwright+Axe, Karate `3/3`), `verify_roadmap_consistency.py --require-living-roadmap` | Partial PASS (`Steps 14–16` synced); final `4/4` closure after Step 13 |
