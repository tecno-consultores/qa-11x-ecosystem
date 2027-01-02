<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global 24-step coordination queue across all `10` repositories of the QA-11X suite + sister interoperability with `ops-11x` (`Waves 1–3` / `12` steps delivered in `v1.0.0`; `Wave 4` / `3/3` offline steps certified in `v1.1.0` with Step `13` formally closed as deferred due to unavailable external runners/quota; `Wave 5` / `4/4` steps graduated in `v1.2.0`; `Wave 5.5` / `4/4` stabilization steps graduated in `v1.2.1` + `ops-11x v1.0.1`; `v1.2.2–v1.4.3` Audit Remediation, `QA-LAB-11X-STD`, IaC Stack #16, Polyglot/Kotlin, Skills #14–#15, Layer 14/MG-05–06, Branch Handoff, Remote SSH Workspace Runner & Multi-Arch `base-ops-11x:2.1.1`)  
**Active Wave:** `None` *(Maintenance mode — all planned offline waves graduated to [CHANGELOG.md](CHANGELOG.md); ready for next wave)*  
**Next Step in Queue:** `None` *(Step 13 (`4.1`) formally closed/deferred — external live multi-agent/quota requirements not available; all offline benchmark tooling remains 100% ready)*  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered History (`v0.1.0` baseline + `Waves 1–3` Steps 1–12 / Suite `v1.0.0` + `Wave 4` Offline Steps 14–16 / `v1.1.0` + `Wave 5` Steps 17–20 / Suite `v1.2.0` + `Wave 5.5` Steps 21–24 / Suite `v1.2.1` + `ops-11x v1.0.1` + `v1.2.2–v1.4.3` Audit Hardening, `QA-LAB-11X-STD`, IaC/Polyglot `v3.26`, Skills #14–#15 `v3.28`, L14/Anti-Cheat `v3.29`/`lab 1.6.0`, Branch Handoff `v3.31` & Remote SSH Runner `v3.32.1`):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md) and each sibling repository's `CHANGELOG.md`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | **None (`0` open waves).** All `23/23` offline engineering steps (`Waves 1–3`, `Wave 4` offline Steps `14–16`, `Wave 5`, `Wave 5.5` + `ops-11x v1.0.1`, plus `v1.2.2–v1.4.3`) are **`100%` Certified & Graduated** to [CHANGELOG.md](CHANGELOG.md). |
| **Overall Progress** | `23 / 23` executable offline steps completed (`Waves 1–3 v1.0.0: 12/12 ✅` · `Wave 4 v1.1.0: 3/3 offline ✅ + Step 13 closed/deferred` · `Wave 5 v1.2.0: 4/4 ✅` · `Wave 5.5 v1.2.1 + ops-11x v1.0.1: 4/4 ✅` · `11/11` v1.0.0 + `5/5` Wave 4–5 + `ops-11x` contracts Frozen · `10/10` consumer repos Pure Thin-Repo + `tier: "enterprise"` + `llms.txt <= 4 KB`) |
| **Closed / Deferred External Item** | **Step 13 (`4.1`) — Live Public Agentic Benchmark Study (`N=12, runs=5`):** Formally closed as **Not Executed (External Requirements Not Met)** because the external multi-agent harnesses and live frontier API quota (`120` live runs) are not available in this environment. All offline tooling (`qa-11x-lab`, `qa-11x-bench`, and `/benchmarks/` Virgin `runs: []` snapshot) remains `100%` built, verified, and ready for future opt-in execution. |
| **Live Artifacts & Git Release Tags** | **Live Registries:** `@sinfallas/mcp-qa-11x@3.32.1` & `@sinfallas/qa-11x-ui@1.3.0` (npmjs + Official MCP Registry LIVE), `sinfallas/qa-11x-hub-api:1.2.2@sha256:9d521aa1...` & `sinfallas/qa-11x-hub-web:1.2.2@sha256:6cd349fa...` (Docker Hub multi-arch `amd64`/`arm64` LIVE, unchanged in `v1.2.3`), `sinfallas/base-ops-11x:2.1.1@sha256:8b5751ca...` (multi-arch `amd64`/`arm64`, zero Ansible LIVE), `sinfallas/base-python-uv:3.15@sha256:b7b2fe03...` (`squawk`+`cosign`+`zizmor` LIVE), `sinfallas/base-sast-opengrep:2.2.0@sha256:759284e4...` (`42` rules incl. HCL LIVE), `sinfallas/base-opentofu:1.13@sha256:83c90756...` & `sinfallas/base-terraform:1.17@sha256:7fb28d03...` (IaC multi-arch LIVE), `sinfallas/base-c-cpp:{15,14,13}` (`:15@sha256:d00a0a1d...`, C/C++/Asm multi-arch `MIT` LIVE) & `sinfallas/base-linux-kernel:{15,14,13}` (`:15@sha256:a3336a0c...`, Linux Kernel bug-hunting multi-arch `MIT` LIVE), Ubuntu Launchpad PPA [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff) (`qa-11x-compliance-bundle` `1.2.3-1`, `qa-11x-fleet-sync` `1.3.1-1`, `qa-11x-hub-ingest` `1.2.3-1`, `ops-11x-target-host`, `ops-11x-runner-host`), `https://qa-11x.tecnoconsultores.net/`, `https://docs-11x.tecnoconsultores.net/`. **Latest Git Tags (`origin`):** `qa-11x` `3.33.0`, `qa-11x-ui` `v1.3.0`, `qa-11x-hub` `v1.2.3`, `qa-11x-compliance-bundle` `v1.2.3`, `qa-11x-fleet-sync` `v1.4.0`, `qa-11x-ci-adapters` `v1.2.0`, `qa-11x-bench` `v1.1.0`, `qa-11x-lab` `1.7.0`, `qa-11x-ecosystem` `v1.5.0`. |

---

## 📊 Active & Planned Ecosystem Waves

_No active ecosystem waves are currently in progress. All Waves `1–5.5` (including Wave 4 offline Steps `14–16`, with Step `13` formally closed/deferred due to unavailable external live runners/quota) have been graduated to [CHANGELOG.md](CHANGELOG.md). New cross-repo waves will be registered here just-in-time with an `APPROVED` EARS spec in `docs/specs/ecosystem/`._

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
  - All primary suite channels are **LIVE** (`@sinfallas/mcp-qa-11x@3.32.1` and `@sinfallas/qa-11x-ui@1.3.0` on npmjs + Official MCP Registry, `sinfallas/qa-11x-hub-{api,web}:1.2.2` multi-arch on Docker Hub, signed Ubuntu `24.04`/`26.04` `.deb` packages on [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff), `qa-11x-website` + `docs-11x` on Cloudflare Pages, and `10/10` SemVer tags on GitHub).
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
