<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Ecosystem Spec: Mandate #5 — Strict AI Token Economy (`QA-AI-TOKEN-ECON-01`)

- **Spec-ID:** SPEC-ECOSYSTEM-AI-TOKEN-ECONOMY
- **Status:** APPROVED
- **Origin:** FORWARD
- **Scope:** `qa-11x-ecosystem/`, `qa-testing-blueprints/`, `qa-11x-compliance-bundle/`, `qa-11x-fleet-sync/`, `qa-11x-ci-adapters/`, `qa-11x-hub/`, `qa-11x-ui/`, `qa-11x-bench/`, `qa-11x-lab/`, `qa-11x-website/`
- **Updated:** 2026-12-17

> **Cross-References:** Implements **Section 8 (Mandate #5 — `QA-AI-TOKEN-ECON-01`)** across all `10` `qa-11x*` repositories while preserving `100%` of the `11/11` frozen `v1.0.0` + `5/5` Wave 4–5 contracts (`CONTRACTS.md`), `20/20` canonical MCP tools, `_budgets.py` caps (`I3`), `SEP-1865` (`1` model tool, `5` `app_*`, `4` tabs, `< 2 MiB`), `ADR-001` (`62` SSG routes, `7` header links), Rule Zero ephemeral Docker, and `QA-GIT-GATE-01`.

---

## 1. Requirements (EARS)

- **REQ-001** `[MUST]` (`Event-driven` + `Unwanted`): WHEN any QA-11X CLI, Python/Node validator, or wrapper executes with `--json` (across `qa-testing-blueprints/.agents/scripts/{sarif_baseline,verify_pg_migration_safety,cosign_sidecar,select_tests_by_blast_radius}.py`, `qa-testing-blueprints/mcp-server/src/cli/`, `qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, `qa-11x-ci-adapters`, `qa-11x-hub/scripts/hub_ingest_client.py`, and `qa-11x-bench`), THE SYSTEM SHALL emit compact minified JSON (`separators=(",", ":")` / `JSON.stringify(obj)` without pretty indentation), omit `null`/empty optional fields where additive, strip all ANSI escape sequences (`\x1b[`, enforcing `NO_COLOR=1` when `!isatty(stdout)` or `--json`), emit zero ASCII banners or verbose progress noise on `stdout`, enforce **Pass-Quiet** (`PASS --json <= 2048` bytes by default, summary-first with `--full` opt-in when full item arrays are requested), and enforce **Fail-Verbose bounded** (`FAIL --json <= 8192` bytes by capping actionable findings/errors to `--limit` default `15–20` items with `truncated: true`, `remaining: N`, and `report_path` under `.agents/.cache/` when massive failures occur, never dumping raw SARIF/SBOM/OSCAL/logs to `stdout`); IF any `--json` output emits ANSI escapes, exceeds `2048 B` on default `PASS`, or dumps unbounded arrays (`> 8192 B` without `truncated: true`) on massive `FAIL` THEN `tests/lab/` SHALL fail closed (`rc != 0`).
- **REQ-002** `[MUST]` (`Ubiquitous` + `Unwanted`): THE SYSTEM SHALL enforce lean MCP `tools/list` schemas across both MCP servers (`@sinfallas/mcp-qa-11x` = strictly `20` canonical tools; `@sinfallas/qa-11x-ui` = strictly `1` model-visible tool + `5` `app_*` loaders): every tool `description` SHALL be `<= 160` characters, every parameter `description` SHALL be `<= 80` characters, inline schema examples SHALL be omitted (delegated to `references/*.md`), `qa-11x-ui` `tools/list` JSON SHALL remain `<= 4096` bytes, and `mcp-qa-11x` `tools/list` JSON SHALL remain `<= 22528` bytes in `--toolset=full` (`<= 14336` bytes in `--toolset=core`, down from `35973 B` / `20963 B`), recomputing `mcp_tools_catalog_sha256` cleanly in `manifest.json`; IF any tool description exceeds `160` chars, any parameter description exceeds `80` chars, or `tools/list` exceeds its byte budget THEN unit tests and `qa-11x-lab` SHALL fail closed (`rc != 0`).
- **REQ-003** `[MUST]` (`Ubiquitous` + `Unwanted`): THE SYSTEM SHALL enforce progressive AI-agent documentation budgets across all `10/10` repositories: root `llms.txt <= 4096` bytes (splitting `qa-testing-blueprints/llms.txt` from `22665 B` into a dense `<= 4096 B` index preserving every `verify_docs_invariants.py` skill/tool/resource token + companion `llms-full.txt` for full narrative detail) and root `AGENTS.md <= 8192` bytes (codifying `QA-AI-TOKEN-ECON-01` in `qa-11x-ecosystem/AGENTS.md` without exceeding `8192 B`, and adding `.agents/skills/qa-11x-architect/references/18-ai-token-economy.md` without modifying `_budgets.py` constants); IF any repository's `llms.txt` exceeds `4096 B`, `AGENTS.md` exceeds `8192 B`, or `verify_docs_invariants.py` fails THEN certification SHALL fail closed (`rc != 0`).
- **REQ-004** `[MUST]` (`Ubiquitous` + `Unwanted`): THE SYSTEM SHALL add deterministic, offline (`--network none`, `$0`, Zero-Footprint) **`QA-AI-TOKEN-ECON-01` automated verification gates** into `tests/lab/` across all `6` satellites (`qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, `qa-11x-ci-adapters`, `qa-11x-hub`, `qa-11x-ui`, `qa-11x-bench`) AND `qa-11x-lab` (`verify-resources-and-toolsets.mjs` + `verify-cli.mjs`) asserting: (a) `PASS --json <= 2048 B`, (b) massive synthetic `FAIL --json <= 8192 B` with `truncated === true` and `remaining > 0`, (c) `0` ANSI escape sequences (`\x1b[`) in `--json`, (d) `llms.txt <= 4096 B` & `AGENTS.md <= 8192 B`, and (e) MCP `tools/list` byte & description length caps; IF any gate fails THEN `make qa-lab` / `./harness/run-lab.sh` SHALL exit non-zero (`rc != 0`).
- **REQ-005** `[MUST]` (`Ubiquitous` + `Unwanted`): THE SYSTEM SHALL maintain `100%` backward compatibility for on-disk file schemas (`bundle-manifest.json`, `oscal-assessment-results.json`, `fleet.lock.json`, `ci_gate_result.json`, `pr_verdict_attestation.json`, `mutation_summary.json`, `sarif-baseline.json`, `leaderboard.json`), `>= 95%` test coverage, `CC <= 5`, bilingual EN+ES docs mirrored on `qa-11x-website` (`62` exact SSG routes, `7` header links, `18` `qa-11x-architect` references), zero touches to sibling `../ops-11x`, and `QA-GIT-GATE-01` (certified local `git commit` only, NEVER automated `git push`/`npm publish`/`docker push`).

---

## 2. Out of Scope (Anti-YAGNI)

- Changing canonical on-disk artifact schemas (`pr_verdict_attestation.json`, `fleet.lock.json`, `bundle-manifest.json`, `ci_gate_result.json`, `leaderboard.json`) or breaking bit-for-bit `compliance-bundle` archive determinism (`v1.0.0` parity preserved).
- Touching sibling repository `../ops-11x` (strict isolation boundary).
- Adding new MCP tools beyond `20` (`qa-11x`) / `1` (`qa-11x-ui`) or new website routes beyond `62`.
- Automated `git push`, `npm publish`, `docker push`, or Cloudflare deploy (`QA-GIT-GATE-01`).

---

## 3. Verified Pre-Execution Audit Baseline (`2026-12-16`)

| Surface Audited | Current Measured State | Target (`QA-AI-TOKEN-ECON-01`) |
| :--- | :--- | :--- |
| `mcp-qa-11x` `tools/list` (`full`, 20 tools) | `35,973 B` (`~8,994` tok/turn), `12` tools `> 160c`, `53` params `> 80c` | `<= 22,528 B`, `0` tools `> 160c`, `0` params `> 80c` |
| `mcp-qa-11x` `tools/list` (`core`, 13 tools) | `20,963 B` (`~5,241` tok/turn), `7` tools `> 160c`, `39` params `> 80c` | `<= 14,336 B`, `0` tools `> 160c`, `0` params `> 80c` |
| `qa-11x-ui` `tools/list` (6 tools: 1 model + 5 app) | `3,303 B` (`0` tools `> 160c`, `0` params `> 80c`) | Already PASS — lock with automated `qa-lab` gate (`<= 4,096 B`) |
| Root `llms.txt` (`10/10` repos) | `9/10` PASS (`2,546–3,516 B`); `qa-testing-blueprints` = `22,665 B` | `10/10` `<= 4,096 B` (`qa-testing-blueprints` split -> `llms.txt` + `llms-full.txt`) |
| Root `AGENTS.md` (`10/10` repos) | `10/10` PASS (`1,560–8,035 B`) | `10/10` `<= 8,192 B` (codify `QA-AI-TOKEN-ECON-01` within cap) |
| CLI `--json` stdout (`10` scripts/CLIs) | `10/10` pretty-printed (`indent=2`), `0/10` capped/truncated on massive FAIL | Compact minified JSON, `PASS <= 2 KB`, `FAIL <= 8 KB` (`top 15–20` + `truncated`/`remaining`), `0` ANSI |

---

## 4. Conformance Matrix

| REQ-ID | Priority | Status | Implementation | Verification Test | Notes |
| :--- | :---: | :---: | :--- | :--- | :--- |
| REQ-001 | MUST | PASS | `qa-testing-blueprints` (`525abd8`: `_common.py`, `sarif_baseline.py`, `verify_pg_migration_safety.py`, `cosign_sidecar.py`, `select_tests_by_blast_radius.py`, `cliArgHelpers.ts`, `quickstart.ts`), `compliance-bundle` (`2aafb83`), `fleet-sync` (`94cc58b`), `ci-adapters` (`314dd9b`), `hub` (`bfb71ee`), `bench` (`56420ea`) | `test_wave5_sarif_squawk_cosign.unit.py`, `cli-doctor-upgrade.unit.ts`, satellite `tests/*.unit.*` & `tests/lab/`, `qa-11x-lab` `cli:mandate5-ai-token-economy` (`d09471f`) | Compact minified ANSI-free `--json`, `PASS <= 2 KB`, bounded massive `FAIL <= 8 KB` (`--limit` default `20`, `truncated: true`, `remaining > 0`, `--full`/`--full-json`) |
| REQ-002 | MUST | PASS | `qa-testing-blueprints` (`525abd8`: `mcp-server/tools-catalog.json`, `src/types.ts`, `src/server/v2Schemas.ts`, `manifest.json` `mcp_tools_catalog_sha256`), `qa-11x-ui` (`7de9015`) | `live-mcp-protocol.test.ts` (`1061/1061` Vitest), `qa-11x-ui/tests/lab/verify-lab.mjs`, `qa-11x-lab` `m5:ai-token-economy-budgets` (`44/44`) | `mcp-qa-11x` `tools/list`: `full = 22,050 B <= 22,528 B` (`-38.7%`), `core = 12,965 B <= 14,336 B` (`-38.2%`), `0` tools `> 160c`, `0` params `> 80c`; `qa-11x-ui = 3,303 B <= 4,096 B` |
| REQ-003 | MUST | PASS | `qa-testing-blueprints` (`525abd8`: `llms.txt = 3,553 B` + `llms-full.txt`, `18-ai-token-economy.md`, `SKILL.md = 11,657 B`, `AGENTS.md = 7,287 B`), `qa-11x-ecosystem` (`AGENTS.md <= 8,192 B`) | `sync_governance.py --check`, `lint_docs_gate.py`, `bump_version_11x.py --check`, `qa-11x-lab` `m5:ai-token-economy-budgets` | `10/10` repos `llms.txt <= 4,096 B`, `10/10` repos `AGENTS.md <= 8,192 B`, `_budgets.py` unchanged |
| REQ-004 | MUST | PASS | Embedded `QA-AI-TOKEN-ECON-01` lab gates across `6/6` satellites (`2aafb83`, `94cc58b`, `314dd9b`, `bfb71ee`, `56420ea`, `7de9015`) + `qa-11x-lab` (`d09471f`) | `compliance-bundle` (`0.83s`), `fleet-sync` (`0.46s`), `ci-adapters` (`0.06s`), `hub` (`0.04s`), `bench` (`0.08s`), `ui` (`0.72s`), `qa-11x-lab` `44/44` MCP + `16/16` CLI + `E2E-01`/`E2E-02` (`18s`, `9/9` Zero-Footprint) | All offline (`--network none`, `$0`, Zero-Footprint) |
| REQ-005 | MUST | PASS | `qa-11x-website` (`8e56903`), `qa-11x-ecosystem` (`AGENTS.md`, `CHANGELOG.{md,es.md}`, `docs/specs/ecosystem/README.{md,es.md}`) | `qa-11x-website` (`40/40` / `90/90` Vitest, `SSG_ROUTES=62`, `edge:check` PASS, `318` upstream artifacts), `verify_roadmap_consistency.py --require-living-roadmap`, `E2E-01` Stage 4 bit-identical PASS | `100%` on-disk schema & `v1.0.0` determinism parity preserved; `0` touches to `ops-11x`; local commits only (`QA-GIT-GATE-01`) |
