<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global 12-step coordination queue across all `10` repositories of the QA-11X suite  
**Active Wave:** `Wave 1` (`Milestone 1`, `0/12` steps completed)  
**Next Step in Queue:** **Step 1** — `qa-testing-blueprints` (`Milestone 43`)  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered Baseline (`v0.1.0` satellites + `qa-11x v3.20.1`):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md) and each sibling repository's `CHANGELOG.md`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | `Wave 1` (`Milestone 1`) — Core contracts, lab isolation, fleet lock fix, website hygiene, and enterprise governance baseline |
| **Overall Progress** | `0 / 12` steps completed (`Wave 1: 0/4` · `Wave 2: 0/5` · `Wave 3: 0/3`) |
| **Next Recommended Step** | **Step 1** (`qa-testing-blueprints` `Milestone 43` — unblocks `5` satellites simultaneously) |
| **Parallelizable Right Now** | **Steps 1, 2, 3, 4** have zero mutual dependencies (keeping Docker serialized `QA_MAX_CONCURRENT_CONTAINERS=1`) |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| **Milestone 1** | Wave 1 — Core Contracts, Lab Isolation, Fleet Lock, Website Hygiene & Enterprise Governance | P0 · No upstream blockers (unblocks Wave 2) | ⏳ Pending | 0% |
| **Milestone 2** | Wave 2 — Satellite Parity (`R1–R6`), Embedded Labs (`< 60s`), Publishing Pipelines & `.deb` Packaging | P0 · Depends on Milestone 1 (Wave 1 exit gate) | ⏳ Pending | 0% |
| **Milestone 3** | Wave 3 — Unified Suite Portal, 9-Repo Chained E2E (`E2E-01`/`E2E-02`) & Suite `v1.0.0` Freeze | P1 · Depends on Milestone 2 (Wave 2 exit gate) | ⏳ Pending | 0% |

---

## ⏳ Milestone 1: Wave 1 — Core Contracts, Lab Isolation, Fleet Lock, Website Hygiene & Enterprise Governance

**Priority:** P0 | **Steps:** `1–4` | **Unlocks:** Wave 2 (`Steps 5–9`) and Wave 3 (`Steps 10–12`).  
**Verifiable Exit Criteria:** Core `.agents/schemas/*.schema.json` published (`20/20` tools and `_budgets.py` intact); `qa-11x-fleet-sync` emits certified `fleet.lock.json` `"1.0"` post-`rotate --apply` (`R2`) and supports XDG cache / external `--manifest`; `qa-11x-lab` runs with `0` `docker.sock`, `@sha256:` pins, and emits `results.json` `"1.2.0"` 64-hex (`R4`); `qa-11x-website` passes `QA-GIT-MODE-01` and `QA-GIT-GATE-01`; all `4` Wave 1 repos have `APPROVED` EARS specs, `tier: "enterprise"`, bilingual governance docs, and `tecno-consultores/*` links.

- [ ] **Step 1 — `qa-testing-blueprints` (`Milestone 43`):** Author `APPROVED` EARS spec; publish `.agents/schemas/*.schema.json` (`qa-11x-config.v3`, `qa-evidence.v1`, `pr-verdict-attestation.v1` with `manifest_sha256: string | null`, `session-diagnosis.v1`, `sarif-profile.v1`), additive `diagnose-session` `schema_version: "1.0.0"`, SARIF `partialFingerprints`, and 10-repo Ecosystem links (`make sync-governance lint-docs test-mcp test-py certify`).
- [ ] **Step 2 — `qa-11x-fleet-sync` (`Milestone 1 / v0.2.0`):** Author `APPROVED` EARS spec; fix `rotate --apply → export-lock` (`R2`), freeze `fleet.lock.json` `"1.0"`, harden `oci_client.py` redirects/SSRF, refactor state/cache to XDG + external `--manifest` + `readlink -f` (dual Git-clone / `.deb` readiness), upgrade to `tier: "enterprise"`, add standalone-usage callout + 10-repo Ecosystem block in `README.{md,es.md}`, and ship `tests/lab/` (`make qa-lab < 60s`) + `mutmut >= 80%`.
- [ ] **Step 3 — `qa-11x-lab` (`Milestone 1 / v0.2.0`):** Author `APPROVED` EARS spec; remove `/var/run/docker.sock` mounting (sequential host orchestration), pin `@sha256:` digests, emit `results.json` `"1.2.0"` (64-hex `arm_fingerprints`, `selftest_passed`, `runs_per_task`, `runner` `claude | codex | custom` — `R4`), upgrade `.qa-11x.json` to `tier: "enterprise"` (`"ROADMAP.md": "enabled"`), create missing Spanish governance docs (`README/CHANGELOG/TESTING/SECURITY.es.md`), and sync 10-repo links.
- [ ] **Step 4 — `qa-11x-website` (`Milestone 2`):** Author `APPROVED` EARS spec; restore `100755/+x` (`QA-GIT-MODE-01`) preserving `.agents/scripts/`, rotate `@sha256:` digests, sync `upstream-snapshot.json` to `3.20.1`, add verification-only CI (`QA-GIT-GATE-01`), upgrade `.qa-11x.json` to `tier: "enterprise"`, create missing bilingual governance docs (`README/CHANGELOG/TESTING.es.md`, `SECURITY.{md,es.md}`), and sync 10-repo links.

---

## ⏳ Milestone 2: Wave 2 — Satellite Parity (`R1–R6`), Embedded Labs (`< 60s`), Publishing Pipelines & `.deb` Packaging

**Priority:** P0 | **Steps:** `5–9` | **Depends On:** Milestone 1 (Wave 1 exit gate). | **Unlocks:** Wave 3 (`Steps 10–12`).  
**Verifiable Exit Criteria:** All `6` `v0.1.0` regressions (`R1–R6`) closed with permanent tests; all `6` satellites pass `make qa-lab` in `< 60s` offline (`--network none`, Zero-Footprint); all `10` repos at `tier: "enterprise"` with `0` stale `sinfallas/qa-11x-*` links and `APPROVED` EARS specs; local publishing pipelines ready for `qa-11x-ui` (`npmjs` + MCP Registry), `qa-11x-hub` (Docker Hub multi-arch), `qa-11x-compliance-bundle` (`.deb`), and `qa-11x-fleet-sync` (`.deb` in `v0.3.0`); `qa-11x-bench` emits verified `dist/leaderboard.json` `"1.0.0"` (`$0` offline).

- [ ] **Step 5 — `qa-11x-ci-adapters` (`Milestone 1–2 / v0.2.0–v0.3.0`, deps: Steps 1, 2):** Author `APPROVED` EARS spec; solve runner distribution with `0` new OCI images, publish Azure SARIF to `CodeAnalysisLogs`, enforce `@sha256:` at runtime, emit `ci_gate_result.json` `"1.0.0"` via Python JSON, align SARIF profile (`R6`), add `zizmor` rules, upgrade to `tier: "enterprise"` (`SECURITY.es.md`, fix `4` stale links, add per-provider consumption & GitLab-mirror docs), and ship `tests/lab/` (`make qa-lab < 60s`).
- [ ] **Step 6 — `qa-11x-compliance-bundle` (`Milestone 1–2 / v0.2.0–v0.3.0`, deps: Steps 1, 2, 5):** Author `APPROVED` EARS spec; support `sbom.cyclonedx.json` (`R5`), OSCAL `1.1.3` `back-matter`, SARIF profile (`R6`), `.tar.gz`/multi-JSONL `verify`, `ci_gate_result.json` + VEX + SLSA v1.1 VSA, upgrade to `tier: "enterprise"` (fix `10` stale links, align README scope, add standalone-usage callout), add `readlink -f` + local `make build-deb` (`Architecture: all` `.deb` + `SHA256SUMS`), and ship `tests/lab/` (`< 60s`, `0` source code).
- [ ] **Step 7 — `qa-11x-hub` (`Milestone 1–2 / v0.2.0–v0.3.0`, deps: Steps 1, 2; + 5, 6 for `v0.3.0`):** Author `APPROVED` EARS spec; fix `manifest_sha256: str | null` (`R1`), migrate `fleet_lock.py` to `fleet-sync` `"1.0"` (`R2`), fix SARIF `rejected`/`float()` (`R6`), remove 100-repo KPI cap, Nginx `3m`, KeyDB rate-limit, deduplication + `bundle-manifest.json` ingestion, fix `2` stale links + `"ROADMAP.md": "enabled"`, add local multi-arch Docker Hub publish workflow (`sinfallas/qa-11x-hub-{api,web}`, `docker-compose.prod.yml` pinned `@sha256:`), and ship `tests/lab/` (`< 60s`) + `make qa-lab-live`.
- [ ] **Step 8 — `qa-11x-ui` (`Milestone 1–2 / v0.2.0–v0.3.0`, deps: Step 1; + 5 for `v0.3.0`):** Author `APPROVED` EARS spec; fix `forensicsReader.ts` `{report}` + `.agents/.cache/forensics/` (`R3`), strict `_meta.ui.csp`, `attestation_sha256` verification, `app_list_workspaces`, SARIF profile (`R6`), N-hop paginated SVG + `boundaries.json` (`< 2 MiB`), upgrade to `tier: "enterprise"` (fix `6` stale links + `plugin.json` URL), prepare local `npmjs` (`@sinfallas/qa-11x-ui`) + MCP Registry (`server.json`, `scripts/publicar-mcp.sh`), and ship `tests/lab/` (`< 60s` MCP stdio `:ro`) + `make qa-lab-e2e`.
- [ ] **Step 9 — `qa-11x-bench` (`Milestone 1–2 / v0.2.0–v0.3.0`, deps: Step 3):** Author `APPROVED` EARS spec; ingest `qa-11x-lab` `results.json` `"1.2.0"` 64-hex + `claude | codex | custom` (`R4`), unbiased `pass^k` `C(c,k)/C(n,k)`, bootstrap CIs for `mutation_killed`/`duration_ms`, replace `ipc: host` with `shm_size: "1gb"`, upgrade to `tier: "enterprise"` (fix `2` stale links), and ship `tests/lab/` (`< 60s`, `$0` offline) + `make qa-lab-e2e` producing verified `dist/leaderboard.json` `"1.0.0"`.

---

## ⏳ Milestone 3: Wave 3 — Unified Suite Portal, 9-Repo Chained E2E (`E2E-01`/`E2E-02`) & Suite `v1.0.0` Freeze

**Priority:** P1 | **Steps:** `10–12` | **Depends On:** Milestone 2 (Wave 2 exit gate).  
**Verifiable Exit Criteria:** `qa-11x-website` serves as the unified end-user portal for the full QA-11X suite (`/`, role-based installation guide, `/ecosystem/`, `/benchmarks/` offline validating `index_sha256`); `qa-11x-lab` passes `E2E-01` (`< 90s`) and `E2E-02` with Zero-Footprint across all `9` functional repos (`:ro`); `qa-testing-blueprints` (`Milestone 44`) and all `6` satellites freeze `v1.0.0` contracts with `certify_11x_gate` clean (`QA-TEST-SYNC-01`).

- [ ] **Step 10 — `qa-11x-website` (`Milestone 3`, deps: Steps 4, 9):** First perform a dedicated **Information Architecture & Anti-Saturation UX Restructuring Analysis** (using `refactoring-ui` / progressive disclosure so adding `10` repos, project docs, role-based installation guides, and benchmarks never crowds the UI), author `APPROVED` EARS spec, elevate `qa-11x-website` to the **Official Unified End-User Portal of the entire QA-11X Suite** (with mandatory EN + ES website publishing of every project's documentation), and ship bilingual SSG `/ecosystem/` (`10` repos) and `/benchmarks/` (`sync-leaderboard.mjs` offline validating `dist/leaderboard.json` `"1.0.0"` + `index_sha256`, `0` runtime fetch, `0 v-html`, `0 <form>`).
- [ ] **Step 11 — `qa-11x-lab` (`Milestone 2–3 / v0.3.0–v1.0.0`, deps: Steps 3, 5–10):** Author `APPROVED` EARS spec; add immutable `scenarios/23-ecosystem-e2e-golden` (`:ro`, never mutating `07-*`) and `./harness/run-lab.sh ecosystem` executing `E2E-01` (`golden-chain-offline`, `< 90s`, `0` `docker.sock`) + `E2E-02` (`adversarial-chain-fail-closed`, guarding `R1–R6` + Zero-Footprint across all repos) + opt-in `--with-live-hub`.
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

- **Docker Hub Repositories (Before Step 7):** Operator manually creates `sinfallas/qa-11x-hub-api` and `sinfallas/qa-11x-hub-web` on Docker Hub before running `qa-11x-hub` local `make publish-docker` (`QA-GIT-GATE-01`).
- **GitLab Mirror for CI Components (Before/With Step 5):** Because GitLab does not allow `include: component:` directly from GitHub, maintain a read-only mirror of `tecno-consultores/qa-11x-ci-adapters` on GitLab (e.g., `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) for public GitLab CI/CD Catalog consumers.
- **IDE Multi-Root Workspace:** Attach `/home/sinfallas/Dropbox/git/tecno-consultores/qa-11x-ecosystem` to the IDE workspace so every fresh AI chat automatically loads `AGENTS.md`.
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
