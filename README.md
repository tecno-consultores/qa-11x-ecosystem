<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗼 `qa-11x-ecosystem` — Global Control Plane

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](README.es.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-46b074.svg)](LICENSE)
[![Tier: Enterprise](https://img.shields.io/badge/QA--11X-Enterprise-22d3ee.svg)](.qa-11x.json)
[![Local Sovereignty](https://img.shields.io/badge/Policy-QA--GIT--GATE--01-0ea5e9.svg)](SECURITY.md)

**Global coordination control plane, acyclic wave roadmap, shared contracts registry, cross-repo EARS specs index, and suite-level changelog for all `10` repositories of the QA-11X DevSecOps ecosystem.**

> **Looking for end-user documentation and installation guides?** Visit the **Unified 11X Technical Docs** at **[`docs-11x.tecnoconsultores.net`](https://docs-11x.tecnoconsultores.net/qa-11x/repos/qa-11x-ecosystem/)** (`tecno-consultores/docs-11x`) and the QA-11X Product Portal at **[`qa-11x.tecnoconsultores.net`](https://qa-11x.tecnoconsultores.net/)** (`tecno-consultores/qa-11x-website`). This repository is the **governance & execution control plane** for maintainers and AI coding agents — it contains zero application code and never duplicates per-repository task checklists.

---

## 🗺️ Official 10-Repository Ecosystem Map

| Role | Repository | Purpose | Distribution Channel(s) |
| :--- | :--- | :--- | :--- |
| **Control Plane** | [`tecno-consultores/qa-11x-ecosystem`](https://github.com/tecno-consultores/qa-11x-ecosystem) | Global wave order (`ROADMAP`), shared contracts (`CONTRACTS`), suite changelog, and cross-repo EARS specs | Git (`DOCS_ONLY` governance) |
| **Core Engine** | [`tecno-consultores/qa-11x`](https://github.com/tecno-consultores/qa-11x) *(local: `qa-testing-blueprints`)* | Standard QA-11X blueprints (`18` stacks incl. `c-cpp`, `linux-kernel`, and dual-engine IaC OpenTofu/Terraform), `15` modular skills, `20` canonical MCP tools, `14` CLI commands | `npmjs` (`@sinfallas/mcp-qa-11x`) + MCP Registry |
| **Public Portal** | [`tecno-consultores/qa-11x-website`](https://github.com/tecno-consultores/qa-11x-website) | Official unified end-user portal for the entire QA-11X suite (bilingual SSG, `/ecosystem/`, `/benchmarks/`, `llms.txt`) | Cloudflare Pages (`https://qa-11x.tecnoconsultores.net/`) |
| **Ground-Truth Lab** | [`tecno-consultores/qa-11x-lab`](https://github.com/tecno-consultores/qa-11x-lab) | Multi-stack polyrepo testbed, opt-in A/B runner (`benchmarks/agentic/`), and chained 9-repo E2E (`E2E-01`/`E2E-02`) | Local Git clone + Rule Zero Docker |
| **Fleet Ops** | [`tecno-consultores/qa-11x-fleet-sync`](https://github.com/tecno-consultores/qa-11x-fleet-sync) | Local OCI digest verifier, runtime contract certifier, and atomic `@sha256:` rotator (`53` images) | Standalone Git clone + `.deb` (`Architecture: all`, `v1.3.1`) |
| **CI Adapters** | [`tecno-consultores/qa-11x-ci-adapters`](https://github.com/tecno-consultores/qa-11x-ci-adapters) | Verification-only CI templates for GitLab CI Components, Azure DevOps, Bitbucket, and Forgejo/Gitea | Git ref/SHA-40 (direct GitHub + GitLab mirror) |
| **Compliance** | [`tecno-consultores/qa-11x-compliance-bundle`](https://github.com/tecno-consultores/qa-11x-compliance-bundle) | Deterministic zero-source NIST OSCAL 1.1.3, traceability matrix, and in-toto/SLSA Release Evidence Bundler | Standalone Git clone + `.deb` (`Architecture: all`, `v1.2.3`) |
| **Governance Hub** | [`tecno-consultores/qa-11x-hub`](https://github.com/tecno-consultores/qa-11x-hub) | Self-hosted multi-tenant FastAPI + PG17 RLS + WORM + KeyDB + Vue 3 governance portal (zero source upload) | Docker Compose + Docker Hub (`sinfallas/qa-11x-hub-{api,web}`) |
| **Visual Studio** | [`tecno-consultores/qa-11x-ui`](https://github.com/tecno-consultores/qa-11x-ui) | Strictly read-only `SEP-1865` single-file MCP App (`< 2 MiB`, `1` model tool) for Antigravity, VS Code & MCP hosts | `npmjs` (`@sinfallas/qa-11x-ui`) + MCP Registry |
| **Benchmarks** | [`tecno-consultores/qa-11x-bench`](https://github.com/tecno-consultores/qa-11x-bench) | `$0` offline statistical validator (`pass^k`, bootstrap CI), versioned registry, and `dist/leaderboard.json` builder | Local Git clone + feeds `qa-11x-website` |

---

## 🧭 Control Plane Documents

- **[`ROADMAP.md`](ROADMAP.md):** Active wave, 12-step execution order (`Wave 1 → Wave 2 → Wave 3`), cross-repo dependencies, and exit gates.
- **[`CONTRACTS.md`](CONTRACTS.md):** Registry of all `11` shared contracts, freeze status, compatibility rules, and permanent regression guards (`R1–R6`).
- **[`CHANGELOG.md`](CHANGELOG.md):** Global suite-level changelog recording wave completions and multi-repo governance milestones.
- **[`docs/specs/ecosystem/README.md`](docs/specs/ecosystem/README.md):** Index and authoring policy for cross-repo EARS (`REQ-NNN`) specifications.
- **[`AGENTS.md`](AGENTS.md):** Mandatory operating protocol for AI agents working across the multi-root workspace.
- **[`TESTING.md`](TESTING.md)** & **[`SECURITY.md`](SECURITY.md):** Offline Docker governance validation and local-sovereignty security guarantees (`QA-GIT-GATE-01`, `SEC-06`).
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** & **[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md):** Human & AI contribution guidelines and community standards for the Control Plane.

---

## 🛡️ Non-Negotiable Ecosystem Invariants

- **Local Sovereignty (`QA-GIT-GATE-01`) & Manual Launchpad.net Packaging:** Zero automated `git push`, zero deploy/publish CI workflows (including zero `.deb` GitHub Actions), and zero self-hosted APT repositories; releases (`npmjs`, MCP Registry, Docker Hub) run locally under explicit operator approval, and Debian/Ubuntu `.deb` packages are built and published manually by the operator on **Launchpad.net** from verified repository payloads and path/permission/dependency manifests.
- **Rule Zero & Zero `docker.sock`:** Every build, linter, and test runs inside pinned `@sha256:` non-root ephemeral Docker containers serialized `1` container at a time (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline).
- **Enterprise Bilingual Parity & Website Sync:** All `10` repositories enforce `tier: "enterprise"`, canonical English docs (`*.md`) + 1:1 Spanish mirrors (`*.es.md`), Pattern A Living Roadmaps, Just-In-Time EARS specs, embedded offline labs, and synchronized EN (`/` canonical) + ES (`/es/` mirror) publication of project documentation onto `qa-11x-website`.
- **Workspace Integration:** Keep `qa-11x-ecosystem` added to the IDE multi-root workspace so new AI sessions load `AGENTS.md` automatically.

---

## License

MIT License — Copyright (C) 2026 Jesus Palencia (Creado en Tecno Consultores). See [LICENSE](LICENSE).
