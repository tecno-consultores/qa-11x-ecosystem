<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global 24-step coordination queue across all `10` repositories of the QA-11X suite + sister interoperability with `ops-11x` (`Waves 1–3` / `12` steps delivered in `v1.0.0`; `Wave 4` / `3/4` offline steps certified in `v1.1.0`; `Wave 5` / `4/4` steps graduated in `v1.2.0`; `Wave 5.5` / `4` stabilization steps approved for `v1.2.1` + `ops-11x v1.0.1`)  
**Active Wave:** `Wave 5.5` (`Milestone 5.5 / v1.2.1` + `ops-11x v1.0.1`, `0/4` `🟢 Ready`, `SPEC-ECOSYSTEM-WAVE55-V121` `APPROVED`) · `Wave 4` (`3/4` offline steps PASS; Step `13` deferred awaiting live runner confirmation)  
**Next Step in Queue:** **Step 21 (`5.5.1`) — Batch 1 `CRITICAL` Security & Cross-Repo Contracts (`C-03` → `C-01` → `C-02` Producer-First)** (`qa-testing-blueprints`, `ops-11x`, `qa-11x-ci-adapters`, `qa-11x-lab`, `qa-11x-hub`, `qa-11x-ui`, `qa-11x-fleet-sync`, `qa-11x-ecosystem`)  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered History (`v0.1.0` baseline + `Waves 1–3` Steps 1–12 / Suite `v1.0.0` + `Wave 5` Steps 17–20 / Suite `v1.2.0`):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md) and each sibling repository's `CHANGELOG.md`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | `Wave 5.5` (`Milestone 5.5 / v1.2.1` + `ops-11x v1.0.1`) — 11-Repo Interoperability & Hardening Stabilization (`0/4` `🟢 Ready`, `SPEC-ECOSYSTEM-WAVE55-V121` `APPROVED`); `Wave 4` `Step 13` live benchmark remains deferred pending runner sign-off |
| **Overall Progress** | `19 / 24` total steps completed (`Waves 1–3 v1.0.0: 12/12 ✅` · `Wave 4: 3/4 🚧` · `Wave 5 v1.2.0: 4/4 ✅ Graduated` · `Wave 5.5 v1.2.1: 0/4 ⏳ Approved` · `11/11` v1.0.0 + `5/5` Wave 4–5 additive contracts Frozen · `10/10` repos `tier: "enterprise"` + `llms.txt <= 4 KB`) |
| **Next Recommended Step** | Execute **Step 21 (`5.5.1`)** Batch 1 `CRITICAL` (`C-03` OpenGrep/SARIF → `C-01` `ops-11x` crypto bridge & Stage 9 → `C-02` Producer-First fail-closed Cosign) per [`wave55-ecosystem-hardening.spec.md`](docs/specs/ecosystem/wave55-ecosystem-hardening.spec.md) |
| **Live Artifacts Published** | `@sinfallas/mcp-qa-11x@3.23.1` & `@sinfallas/qa-11x-ui@1.1.0` (npmjs + Official MCP Registry LIVE), `sinfallas/qa-11x-hub-api:1.2.0@sha256:57ad64f6...` & `sinfallas/qa-11x-hub-web:1.2.0@sha256:785a94d9...` (Docker Hub multi-arch `amd64`/`arm64` LIVE), `sinfallas/base-python-uv:3.15@sha256:b7b2fe03...` (`squawk`+`cosign`+`zizmor` LIVE), `sinfallas/base-sast-opengrep:2.2.0@sha256:25f086e7...` (`39` rules LIVE), `https://qa-11x.tecnoconsultores.net/` (`v1.4.1` synced to `QA-11X v3.23` / `3.23.1` LIVE) |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 4** | Wave 4 (`v1.1.0`) — Public Benchmark Study, Brownfield SARIF Baseline, Graphify AST Incremental Mutation & Multi-Framework OSCAL | P1 · Depends on Suite `v1.0.0` (delivered); `Steps 14–16` certified locally, `Step 13` pending live runner confirmation | 🚧 In Progress | 75% |
| **Milestone 5.5** | Wave 5.5 (`v1.2.1` + `ops-11x v1.0.1`) — 11-Repo Interoperability, Security Hardening, Pure Thin-Repo & L08 Mutation Stabilization | P0 · Depends on Wave 5 `v1.2.0` & `ops-11x v1.0.0` (delivered); `SPEC-ECOSYSTEM-WAVE55-V121` `APPROVED` (`23/23` consensus blocks) | ⏳ Pending | 0% |

---

## 🚧 Milestone 4: Wave 4 (`v1.1.0`) — Public Benchmarks, Brownfield DX & Multi-Framework OSCAL

**Priority:** P1 | **Steps:** `13–16` (`3/4` offline steps certified locally; `Step 13` awaiting live runner/model confirmation) | **Depends On:** Suite `v1.0.0` (`Waves 1–3`, delivered).  
**Verifiable Exit Criteria:** `qa-11x-website` `/benchmarks/` and `/es/benchmarks/` publish the first statistically valid `N=12, runs=5` study verified offline via `index_sha256`; `.agents/sarif-baseline.json` enforces TTL (`<= 90d`), automatic ratchet, and fail-closed `CRITICAL`/secret bans; Graphify AST incremental mutation runs across mutator stacks with fail-closed `--full` escalation; `qa-11x-compliance-bundle` supports `--frameworks iso27001,soc2,eu-cra,dora|all` preserving `v1.0.0` bit-for-bit default determinism (`stig,asvs`); `20/20` canonical MCP tools and `_budgets.py` remain untouched.

- [ ] **Step 13 (`4.1`) — First Public Agentic Benchmark Study (`qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`):** Execute opt-in publishable live A/B study (`--suite extended`, `N=12` tasks, `runs=5`, `AB`/`BA` counterbalanced) with `1` primary frontier harness/model, ingest cryptographically via `./scripts/bench.sh ingest`, and sync offline (`index_sha256`, `0` runtime `fetch()`) onto `/benchmarks/` and `/es/benchmarks/` replacing the Virgin `runs: []` snapshot with zero low-sample warnings.
- [x] **Step 14 (`4.2`) — Day-1 Brownfield SARIF Baseline (`qa-testing-blueprints` M45 `7648527` + `qa-11x-lab` `0c0e6e7` + `qa-11x-website` `7a823fe`):** Approved `m45-sarif-brownfield-baseline.spec.md`; published `.agents/schemas/sarif-baseline.schema.json` (`"1.0"`) and Dual-Consumer Python/TS evaluators (`.agents/scripts/sarif_baseline.py` `100755`, `mcp-server/src/security/sarifBaseline.ts`, `sarifIngester.ts` `partialFingerprints` propagation, `audit-cli.ts`, `certify-gate.ts`, `certify_task_completion.sh`) with TTL `<= 90d`, automatic ratchet `--prune`, and fail-closed `CRITICAL`/`SEC-03`/`SEC-04`/`SEC-06`/`SEC-10` bans; certified offline (`1060` Vitest, `475` Pytest, `150` BATS, `73` Karate, `10/10` certify `100%` diff-cov, `qa-11x-lab` `cli:m45-sarif-brownfield-baseline` & `E2E-01`/`E2E-02` PASS) with `20/20` MCP tools untouched.
- [x] **Step 15 (`4.3`) — Graphify AST-Scoped Incremental Mutation (`qa-testing-blueprints` M46 `94c1407` + `qa-11x-ui` `9872e46` + `qa-11x-lab` `c6635da` + `qa-11x-website` `92e7c0e`):** Approved `m46-ast-incremental-mutation.spec.md`; extended `select_tests_by_blast_radius.py --emit-mutation-targets --write-summary` (diff + 1-hop callers, `MSI >= 80%`, fail-closed `--full` escalation on `callers >= 5`, security/auth/RLS, missing/corrupt `graph.json`, `main`/`release/*`, or `--full`), wired `9` stack `Makefile.example` blueprints (`QA_MUTATION_MODE=incremental|full`), published dedicated `.agents/schemas/mutation-summary.v1.schema.json` (`"1.0"`, emitted at `.agents/.cache/mutation_summary.json` outside `.agents/artifacts/` + excluded in `qa-11x-ui` `forensicsReader.ts` per `I8`), and preserved `pr_verdict_attestation.json` v1 root `100%` immutable (`I1`, `HTTP 422 = 0` against `qa-11x-hub` `v1.0.0`); certified offline (`475` Pytest `99.27%`, `100%` diff-cov, `73/73` Karate, `qa-11x-lab` `cli:m46-ast-incremental-mutation` & `E2E-01`/`E2E-02` `16s` PASS) with `_budgets.py` untouched.
- [x] **Step 16 (`4.4`) — Multi-Framework OSCAL Control Mappings (`qa-11x-compliance-bundle` `v1.1.0` `c002514` + `qa-11x-website` `7a823fe`):** Approved `v110-multi-framework-oscal.spec.md`; extended pure Python 3.15 stdlib `control_catalog.py` (`0` deps) with opt-in `--frameworks` (default `stig,asvs` bit-for-bit identical to `v1.0.0`; opt-in `iso27001`, `soc2`, `eu-cra`, `dora`, `all`) across OSCAL `1.1.3` `props`, `traceability-matrix.{json,csv}`, bilingual reports, and OpenVEX `v0.2.0` -> `EU-CRA`/`ISO 27001 A.8.8` linkage; certified offline (`59/59` Pytest `98.34%`, `7/7` BATS `100%` kcov, `mutmut` `87.44%` MSI, `qa-lab` `0.11s`, `E2E-01` Stage 4 bit-identical PASS) and mirrored EN/ES on `qa-11x-website`.

---

## ⏳ Milestone 5.5: Wave 5.5 (`v1.2.1` + `ops-11x v1.0.1`) — 11-Repo Interoperability, Security Hardening, Pure Thin-Repo & L08 Mutation Stabilization

**Priority:** P0 | **Steps:** `21–24` (`0/4` `🟢 Ready`) | **Depends On:** Wave 5 `v1.2.0` + `ops-11x v1.0.0` (delivered) | **Spec:** [`SPEC-ECOSYSTEM-WAVE55-V121`](docs/specs/ecosystem/wave55-ecosystem-hardening.spec.md) (`APPROVED`).  
**Verifiable Exit Criteria:** All `23/23` consensus remediation blocks (`C-01..C-03`, `H-01..H-09`, `M-01..M-09`, `L-01..L-02`) certified under serialized Rule Zero Docker with `0` custom `sinfallas/*` image rebuilds; `ops-11x` passes Stage 9 in `qa-11x-lab` `E2E-01`/`E2E-02` with real OCI digests (`--group ops-11x`); `qa-11x-hub` enforces direct fail-closed Cosign (zero extra DB column) after Producer-First rollout and retires `LegacyFleetLockSchema`; `10/10` consumer repos run Pure Thin-Repo (`0` vendored `.agents/scripts/`); L08 Mutation (`>= 80%` MSI) passes on `mcp-server`/`hub`/`ui`/`bench` prior to monolith modularization; `9/9` Graphify AST graphs refreshed; `20/20` MCP tools, `_budgets.py`, `qa-11x-website` `ADR-001` (`62` routes / `7` header links), Launchpad manual policy, and `QA-GIT-GATE-01` preserved intact.

- [ ] **Step 21 (`5.5.1`) — Batch 1 `CRITICAL` Security & Cross-Repo Contracts (`C-03` → `C-01` → `C-02` Producer-First):** Preserve OpenGrep `CRITICAL` severity, enforce non-baselinable secret rules (`gitleaks`/`trufflehog`/`OPS-SEC-001`) and `R6` precedence in Core/UI/Lab (`C-03`); harden `ops-11x` `deploy_gate.py`/`ops-11x-qa-gate.yml` (`"APTO PARA MERGE"`, `attestation_sha256`, `worktree_clean`, `.hmac`/`.cosign.bundle`, `fleet.lock` `certified=true`), register `ops-11x` in `CONTRACTS.{md,es.md}`, wire Stage 9 in `qa-11x-lab` & `"group": "ops-11x"` in `fleet-sync` (`C-01`); execute Producer-First Cosign rollout (`cosign_sidecar.py --yes`, `ci-adapters 3.23.1`, `live_hub_verify.py --cosign-bundle`) before enabling direct fail-closed Cosign + `.hmac` fleet-lock verification + curve-matched DSSE + `LegacyFleetLockSchema` removal in `qa-11x-hub` and real SHA-256 verification in `qa-11x-ui` (`C-02`).
- [ ] **Step 22 (`5.5.2`) — Batch 2a Pure Thin-Repo, Dual-Consumer Parity & Real Wave 4–5 Lab (`H-01` → `H-02` → `H-03`):** Fix Core `governanceDetector.ts`/`standardReadiness.ts`/`inspect-project.ts`/`inventory.ts`, prune vendored `.agents/scripts/` + `.agents/backups/` + broken `instalar-hooks.sh` from `qa-11x-website` and `ops-11x`, and rewire their `Makefile`/CI/`deploy.sh` to `@sinfallas/mcp-qa-11x` CLI in ephemeral Docker (`H-01`); enforce fail-closed Python↔TS `boundaries.json` parity (`source`/`forbidden`, `0`-node guard, `root`/`shared`), fix `ops-11x/.agents/boundaries.json`, enable `src`-layout ORM detection, `DOCS_ONLY` CALM exemption, and parameterized passwords in `java/docker-compose.qa.yml` (`H-02`); sync Hub `1.2.0`/Core `3.23.1`/`base-python-poetry:3.15`, extend `fleetLockCheck.ts` to subdirectories/official/tagless digests, and replace mocked Wave 4–5 stubs in `qa-11x-lab` with live `select_tests_by_blast_radius.py`, `squawk`, `opengrep`, `sarif-baseline`, `--frameworks all`, Hub `trends` & `Cosign` (`H-03`).
- [ ] **Step 23 (`5.5.3`) — Batch 2b Prod Hardening, Real `ops-11x` Digests, Launchpad Payloads, Anti-SSRF & MCP Guard (`H-04`..`H-09`):** Harden `qa-11x-hub` prod (KeyDB ACL + `internal: true`, frontend `read_only` + `USER 101`, `uvicorn --proxy-headers` + Nginx `429` test, `+6` Karate v1.2.0, PG17 RLS, Playwright `TrendsPanel` SVG + `360px`) and `ops-11x` (KeyDB ACL + resolve `7` real upstream OCI digests via `--group ops-11x`) (`H-04`); migrate `fleet-sync` & `compliance-bundle` from `make build-deb`/`control.in` to Launchpad `packaging/deb-payloads/*/MANIFEST.json` + clean `4` `ops-11x` residues (`H-05`); align SARIF `SEC-06`/`SEC-PATH-01`/`I4`/64-hex in `ci-adapters`, `ops-11x`, `ui` (`H-06`); implement Pre-DNS `_PinnedHTTPSConnection` + redirect validation + `MAX_BYTES` in `fleet-sync/oci_transport.py` (`H-07`); harden `@sinfallas/mcp-ops-11x` (`OPS11X_WORKSPACE_ROOTS`, controlled local-scaffold `bootstrap_or_merge_ops` with `annotations` + `confirm_local_write`, frozen `pnpm-lock.yaml`) (`H-08`); pin `verificar-secretos.sh` to existing `base-bash-qa@sha256:` + `--cap-drop=ALL`, update Trivy matrix, and pin `qa-11x-website/docker-compose.qa.yml` (`H-09`).
- [ ] **Step 24 (`5.5.4`) — Batch 3 Structural Hygiene, L08 Mutation Before Monolith Splits, AST Rebuild & Portal Sync (`M-01`..`M-09`, `L-01`..`L-02`):** Enforce default-deny RFC1918 + `OPS11X_DRIFT_ALLOW_CIDRS` (`M-01`), isolate `pumba` to `docker-compose.chaos.yml.example` (`M-02`), harden SSH `ops-11x-deploy-gate` (`M-03`), move Stryker HTML to `StrykerOutput/mutation.html` + code-point sort (`M-04`), propagate Wave 4–5 + `4` CALM relations in `compliance-bundle` and remove `"skipped"` from `ci-adapters`/`ui` (`M-06`), activate L08 Mutation (`>= 80%` MSI) in `mcp-server`/`hub`/`ui`/`bench` BEFORE modularizing `VIBE-ARCH-004` monoliths + purge nested `fleet-sync/graphify-out/graphify-out/` + rebuild `9/9` AST graphs (`M-05`), sync versions/counts/CALM/Hub `lefthook.yml`/Docker `README.{md,es.md}`/`ops-11x` EN/ES card on `qa-11x-website` (`ADR-001` intact), add `preview-ui.sh` BATS + `--json` flags + dynamic E2E regex + `/404` test + `REQ-NNN` links (`M-07`..`M-09`, `L-01`..`L-02`), and run full `9`-stage `qa-11x-lab` certification before graduating Wave 5.5.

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
  - All primary suite channels are **LIVE** (`@sinfallas/mcp-qa-11x@3.23.1` and `@sinfallas/qa-11x-ui@1.1.0` on npmjs + Official MCP Registry, `sinfallas/qa-11x-hub-{api,web}:1.2.0` multi-arch on Docker Hub, `qa-11x-website` `v1.4.1` on Cloudflare Pages, and `10/10` SemVer tags on GitHub).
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
