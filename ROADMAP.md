<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Master Ecosystem Living Roadmap (`ROADMAP.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](ROADMAP.es.md)

**Scope:** Global 12-step coordination queue across all `10` repositories of the QA-11X suite  
**Active Wave:** *None active* — `Wave 1`, `Wave 2`, and `Wave 3` (`12/12` steps, `100%`) graduated to `v1.0.0`  
**Next Step in Queue:** Post-`v1.0.0` operator release distribution (`git tag` / `git push` / `npm publish` / Cloudflare Pages deploy under `QA-GIT-GATE-01`) and optional backlog enhancements  
**Contracts Registry:** [CONTRACTS.md](CONTRACTS.md) · **Suite History:** [CHANGELOG.md](CHANGELOG.md) · **Cross-Repo Specs:** [docs/specs/ecosystem/README.md](docs/specs/ecosystem/README.md)

> **LIVING ROADMAP POLICY (Pattern A — Standard QA-11X):**
> 1. This file tracks **only active (`🚧 In Progress`) and planned (`⏳ Pending`) ecosystem waves**. Granular implementation tasks remain inside each repository's own `ROADMAP.{md,es.md}`.
> 2. Once a wave reaches `100%`, summarize the suite-level release in [CHANGELOG.md](CHANGELOG.md) (and `CHANGELOG.es.md`) and graduate it out of `ROADMAP.{md,es.md}`.
> 3. **Delivered History (`v0.1.0` baseline + `Wave 1` Steps 1–4 + `Wave 2` Steps 5–9 + `Wave 3` Steps 10–12 / Suite `v1.0.0` Freeze):** Permanently preserved in [CHANGELOG.md](CHANGELOG.md) and each sibling repository's `CHANGELOG.md`.

---

## 🧭 Current Status Snapshot

| Dimension | Current State |
| :--- | :--- |
| **Active Wave** | *None active* — All `3` planned waves (`Wave 1`, `Wave 2`, `Wave 3`) graduated (`100%`) |
| **Overall Progress** | `12 / 12` steps completed (`Wave 1: 4/4 ✅` · `Wave 2: 5/5 ✅` · `Wave 3: 3/3 ✅` · `11/11` contracts Frozen `v1.0.0` · `10/10` repos `tier: "enterprise"`) |
| **Next Recommended Step** | Approve the `2` staged npmjs releases (`@sinfallas/mcp-qa-11x@3.22.0` & `@sinfallas/qa-11x-ui@1.0.0`) with 2FA on npmjs.com, then run `--registry-only` to publish both to the Official MCP Registry |
| **Live Artifacts Published** | `https://qa-11x.tecnoconsultores.net/` (`v1.3.0`, `62` EN/ES routes + `/ecosystem/` + `/benchmarks/` LIVE), `sinfallas/qa-11x-hub-{api,web}:1.0.0` (`linux/amd64,linux/arm64` LIVE on Docker Hub), `@sinfallas/mcp-qa-11x@3.22.0` & `@sinfallas/qa-11x-ui@1.0.0` (submitted to npmjs Staged Publishing) |

---

## 📊 Active & Planned Ecosystem Waves

| Milestone | Wave Name | Priority & Cross-Repo Dependencies | Status | Progress |
| :--- | :--- | :--- | :---: | :---: |
| *None active* | All `12/12` planned steps across `Waves 1–3` (`v1.0.0` Suite Contract Freeze) have graduated to [CHANGELOG.md](CHANGELOG.md). All `10/10` repositories are certified locally under Rule Zero and `QA-GIT-GATE-01`. | Suite Maintenance & Post-`v1.0.0` Opt-In Backlog | ✅ Up to Date | 100% |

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
  - Approve staged npmjs releases (`@sinfallas/mcp-qa-11x@3.22.0` and `@sinfallas/qa-11x-ui@1.0.0`) via 2FA on npmjs.com, then run `./scripts/publicar-mcp.sh --registry-only` in both repos to register both `server.json` files in the Official MCP Registry (`qa-11x-website` `v1.3.0` is already live on Cloudflare Pages and `sinfallas/qa-11x-hub-{api,web}:1.0.0` are already live multi-arch on Docker Hub).
  - `qa-11x-fleet-sync`: run live online multi-repo digest rotation (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) across sibling repos whenever base images are rebuilt.
- **GitLab Mirror for CI Components:** Maintain a read-only mirror of `tecno-consultores/qa-11x-ci-adapters` on GitLab (e.g., `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) for public GitLab CI/CD Catalog consumers.
- **IDE Multi-Root Workspace:** Attach `<workspace-root>/qa-11x-ecosystem` to the IDE workspace so every fresh AI chat automatically loads `AGENTS.md`.
- **Deferred Optional Enhancements (Post-`v1.0.0`, Opt-In):**
  - `tecno-consultores/.github` organization profile (`profile/README.md`) pointing to `qa-11x-website` and `qa-11x-ecosystem`.
  - Optional `qa-11x-hub-ingest` client-only `.deb` (`Architecture: all`) wrapping `scripts/hub-ingest.sh` + `hub_ingest_client.py` (while the Hub server distributes via Docker Hub).
  - Optional GPG-signed APT repository (`apt.tecnoconsultores.net`) once `.deb` packages for `qa-11x-compliance-bundle` (`1.0.0`) and `qa-11x-fleet-sync` (`1.0.0`) are published.
  - Optional host-local `docker-qa/` helpers in `qa-11x-fleet-sync` (`audit-sources`, `--include-matrix`, `--offline-trivy-db`, `--report-md`) and read-only `scripts/ecosystem-status.py` (offline Docker).

---

## 🚫 Out of Scope / Non-Goals

- **No Product Code or Duplicated Checklists in `qa-11x-ecosystem`:** Granular implementation tasks live inside each repository's own `ROADMAP.{md,es.md}`; end-user tutorials and installation guides live in `qa-11x-website`.
- **No Global `curl | bash` Remote Installer:** Conflicts with QA-11X supply-chain security; distribution uses verified native channels (`npmjs` + MCP Registry, Docker Hub multi-arch, Git SHA-40 templates, and `Architecture: all` `.deb` + `SHA256SUMS`).
- **No Automated Deploy/Publish CI (`QA-GIT-GATE-01`), No New OCI Image for `ci-adapters`, No PyPI Packaging for `fleet-sync`/`compliance-bundle`, No `.deb` for `qa-11x-bench`, and No New MCP Tools Beyond `20`.**
