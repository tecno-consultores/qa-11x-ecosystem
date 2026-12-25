<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global 24-step coordination queue across all `10` repositories of the QA-11X suite + sister interoperability with `ops-11x` (`Waves 1–3` / `12` steps delivered in `v1.0.0`; `Wave 4` / `3/4` offline steps certified in `v1.1.0`; `Wave 5` / `4/4` steps graduated in `v1.2.0`; `Wave 5.5` / `4/4` stabilization steps graduated in `v1.2.1` + `ops-11x v1.0.1`; `v1.2.2–v1.4.0` Audit Remediation, `QA-LAB-11X-STD`, Post-Wave-6 Backlog, `scripts/ecosystem-status.py`, IaC Stack #16, Level-1 Polyglot Frameworks & First-Class Kotlin JVM)  
**Active Wave:** `Wave 4` (`Milestone 4 / v1.1.0`, `3/4` offline steps PASS; Step `13` deferred awaiting live runner/model confirmation)  
**Next Step in Queue:** **Step 13 (`4.1`) — First Public Agentic Benchmark Study (`qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`)** *(opt-in live `N=12, runs=5` frontier benchmark; pending operator runner/model sign-off)*  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered History (`v0.1.0` baseline + `Waves 1–3` Steps 1–12 / Suite `v1.0.0` + `Wave 5` Steps 17–20 / Suite `v1.2.0` + `Wave 5.5` Steps 21–24 / Suite `v1.2.1` + `ops-11x v1.0.1` + `v1.2.2–v1.4.0` Audit Hardening, `QA-LAB-11X-STD`, Backlog Wave, `ecosystem-status.py`, IaC Stack #16 & Polyglot/Kotlin `v3.26`):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md) and each sibling repository's `CHANGELOG.md`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | `Wave 4` (`Milestone 4 / v1.1.0`) — `3/4` offline steps certified locally; **only `Step 13` live benchmark remains pending operator runner/model sign-off**. `Wave 5.5` (`v1.2.1` + `ops-11x v1.0.1`, all `23/23` consensus blocks) is **`100%` Certified & Graduated** to [CHANGELOG.md](CHANGELOG.md). |
| **Overall Progress** | `23 / 24` total steps completed (`Waves 1–3 v1.0.0: 12/12 ✅` · `Wave 4: 3/4 🚧` · `Wave 5 v1.2.0: 4/4 ✅ Graduated` · `Wave 5.5 v1.2.1 + ops-11x v1.0.1: 4/4 ✅ Graduated` · `11/11` v1.0.0 + `5/5` Wave 4–5 + `ops-11x` contracts Frozen · `10/10` consumer repos Pure Thin-Repo + `tier: "enterprise"` + `llms.txt <= 4 KB`) |
| **Next Recommended Step** | Execute **Step 13 (`4.1`)** opt-in live A/B benchmark study (`--suite extended`, `N=12`, `runs=5`) once the operator selects the target frontier harness/model. |
| **Live Artifacts & Git Release Tags** | **Live Registries:** `@sinfallas/mcp-qa-11x@3.26.0` & `@sinfallas/qa-11x-ui@1.3.0` (npmjs + Official MCP Registry LIVE), `sinfallas/qa-11x-hub-api:1.2.2@sha256:9d521aa1...` & `sinfallas/qa-11x-hub-web:1.2.2@sha256:6cd349fa...` (Docker Hub multi-arch `amd64`/`arm64` LIVE, unchanged in `v1.2.3`), `sinfallas/base-python-uv:3.15@sha256:b7b2fe03...` (`squawk`+`cosign`+`zizmor` LIVE), `sinfallas/base-sast-opengrep:2.2.0@sha256:759284e4...` (`42` rules incl. HCL LIVE), `sinfallas/base-opentofu:1.13@sha256:83c90756...` & `sinfallas/base-terraform:1.17@sha256:7fb28d03...` (IaC multi-arch LIVE), Ubuntu Launchpad PPA [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff) (`qa-11x-compliance-bundle`, `qa-11x-fleet-sync` `1.3.0-1` pushed `87611eb`, `qa-11x-hub-ingest` `1.2.3-1` pushed `d97cf48`, `ops-11x-target-host`, `ops-11x-runner-host`), `https://qa-11x.tecnoconsultores.net/` (`2.0.0`), `https://docs-11x.tecnoconsultores.net/` (`v1.0.1`). **Latest Git Tags (`origin`):** `qa-11x` `3.26.0`, `qa-11x-ui` `v1.3.0`, `qa-11x-hub` `v1.2.3`, `qa-11x-compliance-bundle` `v1.2.3`, `qa-11x-fleet-sync` `v1.3.0`, `qa-11x-ci-adapters` `v1.2.0`, `qa-11x-bench` `v1.1.0`, `qa-11x-lab` `1.5.0`, `qa-11x-ecosystem` `v1.4.0`. |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 4** | Wave 4 (`v1.1.0`) — Public Benchmark Study, Brownfield SARIF Baseline, Graphify AST Incremental Mutation & Multi-Framework OSCAL | P1 · Depends on Suite `v1.0.0` (delivered); `Steps 14–16` certified locally, `Step 13` pending live runner confirmation | 🚧 In Progress | 75% |

---

## 🚧 Milestone 4: Wave 4 (`v1.1.0`) — Public Benchmarks, Brownfield DX & Multi-Framework OSCAL

**Priority:** P1 | **Steps:** `13–16` (`3/4` offline steps certified locally; `Step 13` awaiting live runner/model confirmation) | **Depends On:** Suite `v1.0.0` (`Waves 1–3`, delivered).  
**Verifiable Exit Criteria:** `qa-11x-website` `/benchmarks/` and `/es/benchmarks/` publish the first statistically valid `N=12, runs=5` study verified offline via `index_sha256`; `.agents/sarif-baseline.json` enforces TTL (`<= 90d`), automatic ratchet, and fail-closed `CRITICAL`/secret bans; Graphify AST incremental mutation runs across mutator stacks with fail-closed `--full` escalation; `qa-11x-compliance-bundle` supports `--frameworks iso27001,soc2,eu-cra,dora|all` preserving `v1.0.0` bit-for-bit default determinism (`stig,asvs`); `20/20` canonical MCP tools and `_budgets.py` remain untouched.

- [ ] **Step 13 (`4.1`) — First Public Agentic Benchmark Study (`qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`):** Execute opt-in publishable live A/B study (`--suite extended`, `N=12` tasks, `runs=5`, `AB`/`BA` counterbalanced) with `1` primary frontier harness/model, ingest cryptographically via `./scripts/bench.sh ingest`, and sync offline (`index_sha256`, `0` runtime `fetch()`) onto `/benchmarks/` and `/es/benchmarks/` replacing the Virgin `runs: []` snapshot with zero low-sample warnings.
- [x] **Step 14 (`4.2`) — Day-1 Brownfield SARIF Baseline (`qa-testing-blueprints` M45 `7648527` + `qa-11x-lab` `0c0e6e7` + `qa-11x-website` `7a823fe`):** Approved `m45-sarif-brownfield-baseline.spec.md`; published `.agents/schemas/sarif-baseline.schema.json` (`"1.0"`) and Dual-Consumer Python/TS evaluators (`.agents/scripts/sarif_baseline.py` `100755`, `mcp-server/src/security/sarifBaseline.ts`, `sarifIngester.ts` `partialFingerprints` propagation, `audit-cli.ts`, `certify-gate.ts`, `certify_task_completion.sh`) with TTL `<= 90d`, automatic ratchet `--prune`, and fail-closed `CRITICAL`/`SEC-03`/`SEC-04`/`SEC-06`/`SEC-10` bans; certified offline (`1060` Vitest, `475` Pytest, `150` BATS, `73` Karate, `10/10` certify `100%` diff-cov, `qa-11x-lab` `cli:m45-sarif-brownfield-baseline` & `E2E-01`/`E2E-02` PASS) with `20/20` MCP tools untouched.
- [x] **Step 15 (`4.3`) — Graphify AST-Scoped Incremental Mutation (`qa-testing-blueprints` M46 `94c1407` + `qa-11x-ui` `9872e46` + `qa-11x-lab` `c6635da` + `qa-11x-website` `92e7c0e`):** Approved `m46-ast-incremental-mutation.spec.md`; extended `select_tests_by_blast_radius.py --emit-mutation-targets --write-summary` (diff + 1-hop callers, `MSI >= 80%`, fail-closed `--full` escalation on `callers >= 5`, security/auth/RLS, missing/corrupt `graph.json`, `main`/`release/*`, or `--full`), wired `9` stack `Makefile.example` blueprints (`QA_MUTATION_MODE=incremental|full`), published dedicated `.agents/schemas/mutation-summary.v1.schema.json` (`"1.0"`, emitted at `.agents/.cache/mutation_summary.json` outside `.agents/artifacts/` + excluded in `qa-11x-ui` `forensicsReader.ts` per `I8`), and preserved `pr_verdict_attestation.json` v1 root `100%` immutable (`I1`, `HTTP 422 = 0` against `qa-11x-hub` `v1.0.0`); certified offline (`475` Pytest `99.27%`, `100%` diff-cov, `73/73` Karate, `qa-11x-lab` `cli:m46-ast-incremental-mutation` & `E2E-01`/`E2E-02` `16s` PASS) with `_budgets.py` untouched.
- [x] **Step 16 (`4.4`) — Multi-Framework OSCAL Control Mappings (`qa-11x-compliance-bundle` `v1.1.0` `c002514` + `qa-11x-website` `7a823fe`):** Approved `v110-multi-framework-oscal.spec.md`; extended pure Python 3.15 stdlib `control_catalog.py` (`0` deps) with opt-in `--frameworks` (default `stig,asvs` bit-for-bit identical to `v1.0.0`; opt-in `iso27001`, `soc2`, `eu-cra`, `dora`, `all`) across OSCAL `1.1.3` `props`, `traceability-matrix.{json,csv}`, bilingual reports, and OpenVEX `v0.2.0` -> `EU-CRA`/`ISO 27001 A.8.8` linkage; certified offline (`59/59` Pytest `98.34%`, `7/7` BATS `100%` kcov, `mutmut` `87.44%` MSI, `qa-lab` `0.11s`, `E2E-01` Stage 4 bit-identical PASS) and mirrored EN/ES on `qa-11x-website`.

---

## 🧪 Laboratory & E2E Governance

- **Embedded Satellite Labs (`6/6`, Zero Separate `-lab` Repos):** Each satellite implements `tests/lab/{fixtures/{virgin,nominal,degraded},mutants,verify_lab.*}` executed via `make qa-lab` in `< 60s` offline (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, Zero-Footprint). Browser/Compose suites remain separated under `make qa-lab-e2e` (`ui`, `bench`) and `make qa-lab-live` (`hub` `internal: true`).
- **Ecosystem Chained E2E (`qa-11x-lab`):** `scenarios/23-ecosystem-e2e-golden` (`:ro`) powers `E2E-01` (`golden-chain-offline`, 9 sequential host-orchestrated steps incl. Stage 9 `ops-11x`, `< 90s`) and `E2E-02` (`adversarial-chain-fail-closed`, verifying `R1–R6` + `ops-11x` fail-closed + Zero-Footprint).
- **Control Plane Verification (`qa-11x-ecosystem`):** Validated offline inside `sinfallas/base-python-uv:3.15@sha256:...` (`--network none`, `:ro`) using `verify_roadmap_consistency.py --require-living-roadmap` and bilingual EN↔ES parity checks across all `10` repositories.

---

## 🔗 Integration Contracts & Non-Regression

- Full shared contract matrix (`11` contracts, owners, consumers, versions, freeze states, and regression guards `R1–R6`) is maintained in [CONTRACTS.md](CONTRACTS.md).
- **Evolution Policy:** Additive-only optional fields within `v0.x`/`v1.x`; zero scalar type changes (`int` vs `str`) on existing `schema_version` fields; producers pass exit gates before consumers adopt new contracts.
- **Website Documentation Sync Rule (EN + ES):** Whenever end-user or architectural documentation is created or updated for any repository in the QA-11X suite, it must also be published on `qa-11x-website` in both English (`/` canonical) and Spanish (`/es/` mirror), following the anti-saturation Information Architecture defined before Step 10.

---

## 📌 Operator Manual Release Actions & Deferred Optional Enhancements

- **Operator-Initiated Online Distribution (`QA-GIT-GATE-01`, Manual Only):**
  - All primary suite channels are **LIVE** (`@sinfallas/mcp-qa-11x@3.26.0` and `@sinfallas/qa-11x-ui@1.3.0` on npmjs + Official MCP Registry, `sinfallas/qa-11x-hub-{api,web}:1.2.2` multi-arch on Docker Hub, signed Ubuntu `24.04`/`26.04` `.deb` packages on [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff), `qa-11x-website` `2.0.0` + `docs-11x` `v1.0.1` on Cloudflare Pages, and `10/10` SemVer tags on GitHub).
  - **Manual Debian/Ubuntu Packaging (`Launchpad.net` PPA `ppa:sinfallas/stuff` LIVE):** The operator builds and publishes all Debian/Ubuntu `.deb` packages manually to [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff) (`qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, `ops-11x-target-host`, `ops-11x-runner-host` live for `noble` and `resolute`, plus verified client-only payload `qa-11x-hub-ingest` ready in `qa-11x-hub/packaging/deb-payloads/qa-11x-hub-ingest/MANIFEST.json`; `0` `.deb` GitHub Actions, `0` AI-built `.deb` artifacts, `0` self-hosted APT repo — `apt.tecnoconsultores.net` permanently discarded). Repositories targeting Debian deliver strictly **verified clean payloads** (passing `ShellCheck`/`BATS`/`Pytest`) plus a **clear packaging manifest** (`MANIFEST.json`).
  - `qa-11x-fleet-sync`: run live online multi-repo digest rotation (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) across sibling repos whenever base images are rebuilt.
- **GitLab Mirror for CI Components:** Maintain a read-only mirror of `tecno-consultores/qa-11x-ci-adapters` on GitLab (e.g., `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) for public GitLab CI/CD Catalog consumers.
- **IDE Multi-Root Workspace:** Attach `<workspace-root>/qa-11x-ecosystem` to the IDE workspace so every fresh AI chat automatically loads `AGENTS.md`.
- **Deferred Optional Enhancements (Post-`v1.0.0`, Opt-In):**
  - `tecno-consultores/.github` organization profile (`profile/README.md`) pointing to `qa-11x-website` and `qa-11x-ecosystem`.
  - *(Delivered in `v1.3.0` (`CHANGELOG.md`): verified `qa-11x-hub-ingest` Launchpad payload `1.2.3-1`, `qa-11x-fleet-sync` `v1.2.0` air-gap Trivy / `audit-sources` / `--strict` / `--report-md`, and read-only offline `scripts/ecosystem-status.py`.)*

---

## 🚫 Out of Scope / Non-Goals

- **No Product Code or Duplicated Checklists in `qa-11x-ecosystem`:** Granular implementation tasks live inside each repository's own `ROADMAP.{md,es.md}`; end-user tutorials and installation guides live in `qa-11x-website`.
- **No Global `curl | bash` Remote Installer:** Conflicts with QA-11X supply-chain security; distribution uses verified native channels (`npmjs` + MCP Registry, Docker Hub multi-arch, Git SHA-40 templates, and operator-built **Launchpad.net PPA** `.deb` packages from verified payloads/manifests).
- **No Automated Deploy/Publish CI (`QA-GIT-GATE-01`), No `.deb` GitHub Actions, No AI-Built `.deb` Packages, No Self-Hosted APT Repository (`apt.tecnoconsultores.net`), No New OCI Image for `ci-adapters`, No PyPI Packaging for `fleet-sync`/`compliance-bundle`, No `.deb` for `qa-11x-bench`, and No New MCP Tools Beyond `20`.**
