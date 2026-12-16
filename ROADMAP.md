<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global 20-step coordination queue across all `10` repositories of the QA-11X suite (`Waves 1–3` / `12` steps delivered in `v1.0.0`; `Waves 4–5` / `8` steps planned for `v1.1.0–v1.2.0`)  
**Active Wave:** `Wave 4` (`Milestone 4 / v1.1.0`, `3/4` steps certified locally — Steps `14–16` PASS; Step `13` awaiting operator live runner/model confirmation; `Wave 5 / v1.2.0` queued after Wave 4)  
**Next Step in Queue:** **Step 13 (`4.1`) — First Public Agentic Benchmark Study** (`--suite extended`, `N=12`, `runs=5`, `AB`/`BA` in `qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`, gated on operator runner/model sign-off)  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered History (`v0.1.0` baseline + `Wave 1` Steps 1–4 + `Wave 2` Steps 5–9 + `Wave 3` Steps 10–12 / Suite `v1.0.0` Freeze):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md) and each sibling repository's `CHANGELOG.md`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | `Wave 4` (`Milestone 4 / v1.1.0`) — Public Benchmarks, Brownfield DX & Multi-Framework OSCAL (queued: `Wave 5 / v1.2.0`) |
| **Overall Progress** | `15 / 20` total steps completed (`Waves 1–3 v1.0.0: 12/12 ✅` · `Wave 4: 3/4 🚧` · `Wave 5: 0/4 ⏳` · `11/11` v1.0.0 + `3/3` Wave 4 offline additive contracts Frozen · `10/10` repos `tier: "enterprise"`) |
| **Next Recommended Step** | Confirm frontier runner/model (`claude`, `codex`, or `--runner custom`) to execute **Step 13 (`4.1`)** live opt-in benchmark study (`--suite extended`, `N=12`, `runs=5`), close Wave 4 (`4/4`), and unlock **Wave 5 (`Steps 17–20`)** |
| **Live Artifacts Published** | `@sinfallas/mcp-qa-11x@3.22.0` & `@sinfallas/qa-11x-ui@1.0.0` (LIVE on npmjs + Official MCP Registry), `sinfallas/qa-11x-hub-{api,web}:1.0.0` (`linux/amd64,linux/arm64` LIVE on Docker Hub), `https://qa-11x.tecnoconsultores.net/` (`v1.3.0`, `62` EN/ES routes + `/ecosystem/` + `/benchmarks/` LIVE), Docker Hub repo `sinfallas/base-sast-opengrep` provisioned for `Step 18` |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 4** | Wave 4 (`v1.1.0`) — Public Benchmark Study, Brownfield SARIF Baseline, Graphify AST Incremental Mutation & Multi-Framework OSCAL | P1 · Depends on Suite `v1.0.0` (delivered); `Steps 14–16` certified locally, `Step 13` pending live runner confirmation | 🚧 In Progress | 75% |
| **Milestone 5** | Wave 5 (`v1.2.0`) — PG17 Zero-Downtime Migrations (`Squawk`), Offline Semantic SAST (`OpenGrep`), Offline Asymmetric Signing (`Cosign`) & Hub Trend Analytics | P1 · Depends on Wave 4 (`Step 14` protects legacy repos for `Steps 17–18`; `Step 15` emits MSI for `Step 20`; `Step 16` feeds OSCAL to `Step 19`) | ⏳ Pending | 0% |

---

## 🚧 Milestone 4: Wave 4 (`v1.1.0`) — Public Benchmarks, Brownfield DX & Multi-Framework OSCAL

**Priority:** P1 | **Steps:** `13–16` (`3/4` offline steps certified locally; `Step 13` awaiting live runner/model confirmation) | **Depends On:** Suite `v1.0.0` (`Waves 1–3`, delivered).  
**Verifiable Exit Criteria:** `qa-11x-website` `/benchmarks/` and `/es/benchmarks/` publish the first statistically valid `N=12, runs=5` study verified offline via `index_sha256`; `.agents/sarif-baseline.json` enforces TTL (`<= 90d`), automatic ratchet, and fail-closed `CRITICAL`/secret bans; Graphify AST incremental mutation runs across mutator stacks with fail-closed `--full` escalation; `qa-11x-compliance-bundle` supports `--frameworks iso27001,soc2,eu-cra,dora|all` preserving `v1.0.0` bit-for-bit default determinism (`stig,asvs`); `20/20` canonical MCP tools and `_budgets.py` remain untouched.

- [ ] **Step 13 (`4.1`) — First Public Agentic Benchmark Study (`qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`):** Execute opt-in publishable live A/B study (`--suite extended`, `N=12` tasks, `runs=5`, `AB`/`BA` counterbalanced) with `1` primary frontier harness/model, ingest cryptographically via `./scripts/bench.sh ingest`, and sync offline (`index_sha256`, `0` runtime `fetch()`) onto `/benchmarks/` and `/es/benchmarks/` replacing the Virgin `runs: []` snapshot with zero low-sample warnings.
- [x] **Step 14 (`4.2`) — Day-1 Brownfield SARIF Baseline (`qa-testing-blueprints` M45 `7648527` + `qa-11x-lab` `0c0e6e7` + `qa-11x-website` `7a823fe`):** Approved `m45-sarif-brownfield-baseline.spec.md`; published `.agents/schemas/sarif-baseline.schema.json` (`"1.0"`) and Dual-Consumer Python/TS evaluators (`.agents/scripts/sarif_baseline.py` `100755`, `mcp-server/src/security/sarifBaseline.ts`, `sarifIngester.ts` `partialFingerprints` propagation, `audit-cli.ts`, `certify-gate.ts`, `certify_task_completion.sh`) with TTL `<= 90d`, automatic ratchet `--prune`, and fail-closed `CRITICAL`/`SEC-03`/`SEC-04`/`SEC-06`/`SEC-10` bans; certified offline (`1060` Vitest, `475` Pytest, `150` BATS, `73` Karate, `10/10` certify `100%` diff-cov, `qa-11x-lab` `cli:m45-sarif-brownfield-baseline` & `E2E-01`/`E2E-02` PASS) with `20/20` MCP tools untouched.
- [x] **Step 15 (`4.3`) — Graphify AST-Scoped Incremental Mutation (`qa-testing-blueprints` M46 `94c1407` + `qa-11x-ui` `9872e46` + `qa-11x-lab` `c6635da` + `qa-11x-website` `92e7c0e`):** Approved `m46-ast-incremental-mutation.spec.md`; extended `select_tests_by_blast_radius.py --emit-mutation-targets --write-summary` (diff + 1-hop callers, `MSI >= 80%`, fail-closed `--full` escalation on `callers >= 5`, security/auth/RLS, missing/corrupt `graph.json`, `main`/`release/*`, or `--full`), wired `9` stack `Makefile.example` blueprints (`QA_MUTATION_MODE=incremental|full`), published dedicated `.agents/schemas/mutation-summary.v1.schema.json` (`"1.0"`, emitted at `.agents/.cache/mutation_summary.json` outside `.agents/artifacts/` + excluded in `qa-11x-ui` `forensicsReader.ts` per `I8`), and preserved `pr_verdict_attestation.json` v1 root `100%` immutable (`I1`, `HTTP 422 = 0` against `qa-11x-hub` `v1.0.0`); certified offline (`475` Pytest `99.27%`, `100%` diff-cov, `73/73` Karate, `qa-11x-lab` `cli:m46-ast-incremental-mutation` & `E2E-01`/`E2E-02` `16s` PASS) with `_budgets.py` untouched.
- [x] **Step 16 (`4.4`) — Multi-Framework OSCAL Control Mappings (`qa-11x-compliance-bundle` `v1.1.0` `c002514` + `qa-11x-website` `7a823fe`):** Approved `v110-multi-framework-oscal.spec.md`; extended pure Python 3.15 stdlib `control_catalog.py` (`0` deps) with opt-in `--frameworks` (default `stig,asvs` bit-for-bit identical to `v1.0.0`; opt-in `iso27001`, `soc2`, `eu-cra`, `dora`, `all`) across OSCAL `1.1.3` `props`, `traceability-matrix.{json,csv}`, bilingual reports, and OpenVEX `v0.2.0` -> `EU-CRA`/`ISO 27001 A.8.8` linkage; certified offline (`59/59` Pytest `98.34%`, `7/7` BATS `100%` kcov, `mutmut` `87.44%` MSI, `qa-lab` `0.11s`, `.deb v1.1.0`, `E2E-01` Stage 4 bit-identical PASS) and mirrored EN/ES on `qa-11x-website`.

---

## ⏳ Milestone 5: Wave 5 (`v1.2.0`) — PG17 Migrations (`Squawk`), Offline SAST (`OpenGrep`), `Cosign` & Hub Trends

**Priority:** P1 | **Steps:** `17–20` | **Depends On:** Milestone 4 (`Wave 4`).  
**Verifiable Exit Criteria:** Single batched rebuild of `sinfallas/base-python-uv:3.15` (bundling `squawk` + `cosign` together per `I6`) and dedicated non-root `sinfallas/base-sast-opengrep` registered in `"group": "qa-11x"` (`36` images) in `qa-11x-fleet-sync`; Gate 7 blocks unsafe PG17 locks/rewrites with mandatory `I4` SARIF `2.1.0` sanitization (`0` snippets, relative POSIX URIs, 64-hex `partialFingerprints`); `make qa-sast` runs offline (`--network none`) with `0` false positives on Gold-Standard scenarios; offline `Cosign` detached `.cosign.bundle` sidecars (`I1`, `--tlog-upload=false`, zero root mutation of `pr_verdict_attestation.json`/`fleet.lock.json`) verify alongside HMAC-SHA256 `v1`; `qa-11x-hub` adopts `mutation_msi_pct`/`mutation_mode` in `ci_gate_result.json` Consumer-First (`I1`) and serves time-series trends + Cosign badges with `0` source code uploaded; all M47–M49 agent docs live in `references/*.md`/`docs/` (`I3` `_budgets.py` ceiling intact) and EN/ES docs synced on `qa-11x-website`.

- [ ] **Step 17 (`5.1`) — PostgreSQL 17 Zero-Downtime Migration Guard (`Squawk`, `sinfallas/base-python-uv:3.15` + `qa-11x-fleet-sync` + `qa-testing-blueprints` M47 + `qa-11x-lab`):** Bundle SHA-256-verified static Rust `squawk` (MIT/Apache-2.0) together with `cosign` in `1` batched rebuild of `sinfallas/base-python-uv:3.15` (`I6`) rotated via `qa-11x-fleet-sync`; author `APPROVED` EARS spec; add pure-stdlib `.agents/scripts/verify_pg_migration_safety.py` chained into Gate 7 (`git diff` default + `--all`, `exit 20` N/A) covering raw `.sql` (`--pg-version 17`) + offline Alembic (`upgrade prev:curr --sql` in `fastapi/` + lightweight AST fallback), emitting sanitized `.agents/.cache/sarif/squawk-migrations.sarif` (`I4`: `2.1.0`, `0` snippets/`contextRegion`/`contents`/`rendered`, relative POSIX URIs, 64-hex `partialFingerprints`, `SEC-06`, `0` new MCP tools, docs in `references/*.md` per `I3`).
- [ ] **Step 18 (`5.2`) — Offline Multi-Language Semantic SAST (`OpenGrep`, `sinfallas/base-sast-opengrep` + `qa-11x-fleet-sync` + `qa-testing-blueprints` M48 + `qa-11x-lab`):** Build and certify dedicated non-root `sinfallas/base-sast-opengrep` (Docker Hub repo provisioned; native Linux LGPL-2.1 binary + curated offline OWASP/ASVS ruleset under `/opt/opengrep-rules` for `--network none`, registered in `"group": "qa-11x"` -> `36` images in `qa-11x-fleet-sync` per `I6`); author `APPROVED` EARS spec; wire `make qa-sast` / `run_ephemeral_qa` emitting sanitized `.agents/.cache/sarif/opengrep.sarif` (`I4`: strip `snippet`/`contextRegion`/`contents`/`rendered`, POSIX URIs, 64-hex `partialFingerprints`, `SEC-06`, blocking in `tier: enterprise` with Step 14 baseline support; opt-in in `standard`; `0` false positives on Gold-Standard benchmarks; docs in `references/*.md` per `I3`).
- [ ] **Step 19 (`5.3`) — Offline Asymmetric Cryptographic Signing (`Cosign`, `sinfallas/base-python-uv:3.15` + `qa-testing-blueprints` M49 + `qa-11x-compliance-bundle` + `qa-11x-fleet-sync`):** Author `APPROVED` EARS spec; use batched offline `cosign` (`--key` local + `--tlog-upload=false --offline=true`, `0` SaaS/Rekor required) emitting **detached `.cosign.bundle` sidecars** (`I1` — never mutating `pr_verdict_attestation.json` or `fleet.lock.json` roots) for DSSE/`in-toto` artifacts (`pr_verdict_attestation.json`, `provenance.intoto.jsonl`, `bundle-manifest.json`, `fleet.lock.json`) and optional OCI image signing alongside backward-compatible HMAC-SHA256 `v1`.
- [ ] **Step 20 (`5.4`) — Time-Series Trend Analytics & Cosign Badge in `qa-11x-hub` (`v1.2.0`, `qa-11x-hub` + `qa-11x-ci-adapters` + `qa-11x-website`):** Author `APPROVED` EARS spec; update Hub Pydantic schemas first (`I1` Consumer-First: Hub → `ci-gate-result.v1.schema.json` → `qa-11x-ci-adapters` producer) to ingest optional additive `mutation_msi_pct` + `mutation_mode` (`full|incremental`) from `ci_gate_result.json`, add PG17 RLS Alembic migration (passing `Squawk`), read-only trend APIs (SARIF MTTR via `partialFingerprints`, coverage/MSI curves, `fleet_drift_count` history), pure SVG zero-CDN Vue 3 charts (`0` `v-html`, WCAG 2.1 AA Dark/Light, `0` source code uploaded), Cosign verification badge, and bilingual EN/ES docs on `qa-11x-website`.

---

## 🧪 Laboratory & E2E Governance

- **Embedded Satellite Labs (`6/6`, Zero Separate `-lab` Repos):** Each satellite implements `tests/lab/{fixtures/{virgin,nominal,degraded},mutants,verify_lab.*}` executed via `make qa-lab` in `< 60s` offline (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, Zero-Footprint). Browser/Compose suites remain separated under `make qa-lab-e2e` (`ui`, `bench`) and `make qa-lab-live` (`hub` `internal: true`).
- **Ecosystem Chained E2E (`qa-11x-lab`):** `scenarios/23-ecosystem-e2e-golden` (`:ro`) powers `E2E-01` (`golden-chain-offline`, 8 sequential host-orchestrated steps, `< 90s`) and `E2E-02` (`adversarial-chain-fail-closed`, verifying `R1–R6` fail-closed + Zero-Footprint).
- **Control Plane Verification (`qa-11x-ecosystem`):** Validated offline inside `sinfallas/base-python-uv:3.15@sha256:...` (`--network none`, `:ro`) using `verify_roadmap_consistency.py --require-living-roadmap` and bilingual EN↔ES parity checks across all `10` repositories.

---

## 🔗 Integration Contracts & Non-Regression

- Full shared contract matrix (`11` contracts, owners, consumers, versions, freeze states, and regression guards `R1–R6`) is maintained in [CONTRACTS.md](CONTRACTS.md).
- **Evolution Policy:** Additive-only optional fields within `v0.x`/`v1.x`; zero scalar type changes (`int` vs `str`) on existing `schema_version` fields; producers pass exit gates before consumers adopt new contracts.
- **Website Documentation Sync Rule (EN + ES):** Whenever end-user or architectural documentation is created or updated for any repository in the QA-11X suite, it must also be published on `qa-11x-website` in both English (`/` canonical) and Spanish (`/es/` mirror), following the anti-saturation Information Architecture defined before Step 10.

---

## 📌 Operator Manual Release Actions & Deferred Optional Enhancements

- **Operator-Initiated Online Distribution (`QA-GIT-GATE-01`, Manual Only):**
  - All primary suite channels are **LIVE** (`@sinfallas/mcp-qa-11x@3.22.0` and `@sinfallas/qa-11x-ui@1.0.0` on npmjs + Official MCP Registry, `sinfallas/qa-11x-hub-{api,web}:1.0.0` multi-arch on Docker Hub, `qa-11x-website` `v1.3.0` on Cloudflare Pages, and `10/10` SemVer tags on GitHub).
  - **Manual Debian/Ubuntu Packaging (`Launchpad.net` PPA Only):** The operator builds and publishes all Debian/Ubuntu `.deb` packages manually on **Launchpad.net** (`0` `.deb` GitHub Actions, `0` AI-built `.deb` artifacts, `0` self-hosted APT repo — `apt.tecnoconsultores.net` permanently discarded). Repositories targeting Debian (`qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, etc.) deliver strictly **verified clean payloads** (passing `ShellCheck`/`BATS`/`Pytest`) plus a **clear packaging manifest** (files, exact target paths `/usr/bin/...` & `/usr/share/...`, octal permissions `0755`/`0644`, and `Depends`/`Recommends`/`Conflicts`).
  - `qa-11x-fleet-sync`: run live online multi-repo digest rotation (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) across sibling repos whenever base images are rebuilt.
- **GitLab Mirror for CI Components:** Maintain a read-only mirror of `tecno-consultores/qa-11x-ci-adapters` on GitLab (e.g., `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) for public GitLab CI/CD Catalog consumers.
- **IDE Multi-Root Workspace:** Attach `<workspace-root>/qa-11x-ecosystem` to the IDE workspace so every fresh AI chat automatically loads `AGENTS.md`.
- **Deferred Optional Enhancements (Post-`v1.0.0`, Opt-In):**
  - `tecno-consultores/.github` organization profile (`profile/README.md`) pointing to `qa-11x-website` and `qa-11x-ecosystem`.
  - Optional `qa-11x-hub-ingest` client-only verified payload + Launchpad.net manifest (`scripts/hub-ingest.sh` + `hub_ingest_client.py`, while the Hub server distributes via Docker Hub).
  - Optional host-local `docker-qa/` helpers in `qa-11x-fleet-sync` (`audit-sources`, `--include-matrix`, `--offline-trivy-db`, `--report-md`) and read-only `scripts/ecosystem-status.py` (offline Docker).

---

## 🚫 Out of Scope / Non-Goals

- **No Product Code or Duplicated Checklists in `qa-11x-ecosystem`:** Granular implementation tasks live inside each repository's own `ROADMAP.{md,es.md}`; end-user tutorials and installation guides live in `qa-11x-website`.
- **No Global `curl | bash` Remote Installer:** Conflicts with QA-11X supply-chain security; distribution uses verified native channels (`npmjs` + MCP Registry, Docker Hub multi-arch, Git SHA-40 templates, and operator-built **Launchpad.net PPA** `.deb` packages from verified payloads/manifests).
- **No Automated Deploy/Publish CI (`QA-GIT-GATE-01`), No `.deb` GitHub Actions, No AI-Built `.deb` Packages, No Self-Hosted APT Repository (`apt.tecnoconsultores.net`), No New OCI Image for `ci-adapters`, No PyPI Packaging for `fleet-sync`/`compliance-bundle`, No `.deb` for `qa-11x-bench`, and No New MCP Tools Beyond `20`.**
