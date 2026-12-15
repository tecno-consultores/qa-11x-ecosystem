<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global 12-step coordination queue across all `10` repositories of the QA-11X suite  
**Active Wave:** `Wave 3` (`Milestone 3`, `11/12` steps completed — `Wave 1` & `Wave 2` graduated)  
**Next Step in Queue:** **Step 12** (`qa-testing-blueprints` `Milestone 44` + `6` Satellites `v1.0.0` freeze + Hub Docker Hub multi-arch publish — cross-repo EARS spec `DRAFT` pending human approval)  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered History (`v0.1.0` baseline + `Wave 1` Steps 1–4 + `Wave 2` Steps 5–9):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md) and each sibling repository's `CHANGELOG.md`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | `Wave 3` (`Milestone 3`) — Unified Suite Portal (`qa-11x-website` ✅), 9-repo chained E2E (`qa-11x-lab` `E2E-01`/`E2E-02` ✅) & suite `v1.0.0` freeze |
| **Overall Progress** | `11 / 12` steps completed (`Wave 1: 4/4 ✅` · `Wave 2: 5/5 ✅` · `Wave 3: 2/3` · `11/11` contracts Frozen) |
| **Next Recommended Step** | **Step 12** (`qa-testing-blueprints` `Milestone 44` + `6` Satellites `v1.0.0` freeze + `qa-11x-hub` Docker Hub publish — ratify `wave3-step12-v100-freeze.spec.md` `DRAFT -> APPROVED`, then execute) |
| **Parallelizable Right Now** | **Step 12** is the final step in the 12-step queue (all `E2E-01`/`E2E-02` prerequisites passed in Step 11) |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 3** | Wave 3 — Unified Suite Portal, 9-Repo Chained E2E (`E2E-01`/`E2E-02`) & Suite `v1.0.0` Freeze | P1 · Wave 1 & Wave 2 exit gates satisfied (`10/10` repos `tier: "enterprise"`, `6/6` embedded labs, `11/11` contracts Frozen, `@sinfallas/mcp-qa-11x@3.21.0` live, `E2E-01`/`E2E-02` + `--with-live-hub` certified) | 🚧 In Progress | 67% |

---

## 🚧 Milestone 3: Wave 3 — Unified Suite Portal, 9-Repo Chained E2E (`E2E-01`/`E2E-02`) & Suite `v1.0.0` Freeze

**Priority:** P1 | **Steps:** `10–12` | **Depends On:** Milestone 2 (Wave 2 exit gate).  
**Verifiable Exit Criteria:** `qa-11x-website` serves as the unified end-user portal for the full QA-11X suite (`/`, role-based installation guide, `/ecosystem/`, `/benchmarks/` offline validating `index_sha256`); `qa-11x-lab` passes `E2E-01` (`< 90s`) and `E2E-02` with Zero-Footprint across all `9` functional repos (`:ro`); `qa-testing-blueprints` (`Milestone 44`) and all `6` satellites freeze `v1.0.0` contracts with `certify_11x_gate` clean (`QA-TEST-SYNC-01`).

- [x] **Step 10 — `qa-11x-website` (`b087c18`, `v1.3.0`, Milestone 3 graduated, deps: Steps 4, 9):** Ratified bilingual ADR-001 Anti-Saturation Hub-and-Spoke IA (`docs/adr/001-unified-portal-anti-saturation-ia.{md,es.md}`) and approved `m3-unified-suite-portal.spec.md` (`REQ-001`..`REQ-007`), published `@sinfallas/mcp-qa-11x@3.21.0` live on npmjs + Official MCP Registry, elevated `qa-11x-website` to the Official Unified Suite Portal (`62` canonical EN/ES SSG routes: `<= 7` desktop header links, compact 3-role Home gateway, `/quickstart/#install-by-role` WAI-ARIA switcher, `/ecosystem/` 10-repo hub + `20` `/ecosystem/<slug>/` bilingual project spokes, offline SHA-256 `scripts/sync-leaderboard.mjs`, `/benchmarks/` & `/es/benchmarks/` with Virgin snapshot `runs: []`, `0` runtime fetch, `0 v-html`, `0 <form>`), and certified locally (Vitest `40/40`, `90/90`, `100%` lines / `97.13%` branch, Stryker `80.23%` MSI, Playwright+Axe `30/30`, LHCI `7×3` `100/100/91/100`, Karate `3/3`, BATS `9/9`, Trivy `0`, CALM `6` controls).
- [x] **Step 11 — `qa-11x-lab` (`3dab860`, Milestone 2 `v0.3.0` graduated; portal mirror `qa-11x-website` `fd5e269`, deps: Steps 3, 5–10):** Approved `v030-ecosystem-e2e-chain.spec.md` (`REQ-001`..`REQ-006`); added immutable `scenarios/23-ecosystem-e2e-golden` (`manifest.json` omitted for `R1`, CALM/EARS/SBOM/VEX/forensics/Graphify, preserving `01`..`22` untouched) and host-orchestrated `./harness/run-lab.sh ecosystem` (`make verify-ecosystem`) chaining all `8` offline stages (`E2E-01` across `9` `:ro` sibling repos) + `E2E-02` fail-closed mutants (`R1`–`R6`, `SEC-06`, compliance bit-flip, UI/bench/website tampering + `9/9` Zero-Footprint) in `15s` (`< 90s` budget, `$0`, `0` `docker.sock`, `15/15` scripts `100755`), plus opt-in `--with-live-hub` (`48s`, `internal: true`, `6/6` `HTTP 201`, `dashboard/summary 200`, `SEC-06 422`), `run-lab.sh all` (`42/42` + `12/12` + `10/10`), `benchmark-selftest` (`12/12`), FINOS CALM (`6` nodes/`7` rels/`5` controls), `0` ShellCheck/STIG findings, and bilingual EN/ES mirror in `qa-11x-website` (`fd5e269`).
- [ ] **Step 12 — `qa-testing-blueprints` (`Milestone 44`) + `6` Satellites (`v1.0.0`, deps: Steps 1, 2, 11):** Author `APPROVED` EARS spec; add opt-in `qa-11x doctor --fleet-lock <path>` (`0` new MCP tools), register `sinfallas/qa-11x-hub-{api,web}` in `qa-11x-fleet-sync`, freeze `v1.0.0` contracts across all `6` satellites, and certify the entire `10`-repo suite locally under `QA-GIT-GATE-01`.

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

## 📌 Operator Manual Prerequisites & Deferred Optional Enhancements

- **Wave 1 Operator-Initiated Online Follow-Ups (`QA-GIT-GATE-01`):**
  - `qa-11x-fleet-sync` (`Milestone 1`, `90%`): execute the first live online multi-repo rotation (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) across sibling repos once ready.
- **Docker Hub Repositories (Before Step 7):** Operator manually creates `sinfallas/qa-11x-hub-api` and `sinfallas/qa-11x-hub-web` on Docker Hub before running `qa-11x-hub` local `make publish-docker` (`QA-GIT-GATE-01`).
- **GitLab Mirror for CI Components (Before/With Step 5):** Because GitLab does not allow `include: component:` directly from GitHub, maintain a read-only mirror of `tecno-consultores/qa-11x-ci-adapters` on GitLab (e.g., `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) for public GitLab CI/CD Catalog consumers.
- **IDE Multi-Root Workspace:** Attach `<workspace-root>/qa-11x-ecosystem` to the IDE workspace so every fresh AI chat automatically loads `AGENTS.md`.
- **Deferred Optional Enhancements (Post-Wave 2/3, Opt-In):**
  - `tecno-consultores/.github` organization profile (`profile/README.md`) pointing to `qa-11x-website` and `qa-11x-ecosystem`.
  - Optional `qa-11x-hub-ingest` client-only `.deb` (`Architecture: all`) wrapping `scripts/hub-ingest.sh` + `hub_ingest_client.py` (while the Hub server distributes via Docker Hub).
  - Optional GPG-signed APT repository (`apt.tecnoconsultores.net`) once `.deb` packages for `qa-11x-compliance-bundle` and `qa-11x-fleet-sync` are shipping locally with `SHA256SUMS`.
  - Optional read-only `scripts/ecosystem-status.py` (offline Docker) reading the `9` sibling `ROADMAP.md` files to report wave progress and detect drift against `qa-11x-ecosystem/ROADMAP.md`.

---

## 🚫 Out of Scope / Non-Goals

- **No Product Code or Duplicated Checklists in `qa-11x-ecosystem`:** Granular implementation tasks live inside each repository's own `ROADMAP.{md,es.md}`; end-user tutorials and installation guides live in `qa-11x-website`.
- **No Global `curl | bash` Remote Installer:** Conflicts with QA-11X supply-chain security; distribution uses verified native channels (`npmjs` + MCP Registry, Docker Hub multi-arch, Git SHA-40 templates, and `Architecture: all` `.deb` + `SHA256SUMS`).
- **No Automated Deploy/Publish CI (`QA-GIT-GATE-01`), No New OCI Image for `ci-adapters`, No PyPI Packaging for `fleet-sync`/`compliance-bundle`, No `.deb` for `qa-11x-bench`, and No New MCP Tools Beyond `20`.**
