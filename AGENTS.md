# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
<!-- QA-11X Standard Governance -->

# 🤖 AI Agent Directives & Ecosystem Control Plane — `qa-11x-ecosystem`

<!-- QA_11X_MCP_CONNECTOR_START -->
## 🤖 QA 11X Thin-Repo Connector (`@sinfallas/mcp-qa-11x`)

Project `qa-11x-ecosystem` enforces **Standard QA-11X** (`tier: enterprise`, stacks: `bash-scripts`). Do NOT duplicate global skills/rules locally in `.agents/`.

- **Language Policy:** Interact in user's prompt language; human docs maintain EN canonical (`*.md`) + 1:1 ES mirrors (`*.es.md`); keep `AGENTS.md` and `.agents/**` concise English.
- **Tier & Routing (`qa-11x-architect` + MCP `qa-11x`):** Announce `[QA-11X | Tier: enterprise | Path: <DOCS_ONLY|MICRO_CHANGE|FULL_11X>]` (`.qa-11x.json` v3). Paths: `DOCS_ONLY` (`0` heavy suites; validate roadmap/bilingual parity in Docker), `MICRO_CHANGE` (`<=3` files), `FULL_11X`.
- **Gates:** (1) **Rule Zero** — run validators in non-root ephemeral Docker (`--rm --restart=no --network none --cap-drop=ALL`, serialized `QA_MAX_CONCURRENT_CONTAINERS=1`); (2) **Objective Critique** — verify premises against live files/contracts; (3) **`QA-TEST-SYNC-01`** — keep specs, docs, and validators synced; (4) **`QA-GIT-GATE-01`** — local `git commit` only (NEVER auto-`git push`).
<!-- QA_11X_MCP_CONNECTOR_END -->

---

## 1. Purpose & Strict Boundaries of This Repository

`qa-11x-ecosystem` is the **Global Control Plane** for all `10` repositories in the QA-11X suite (`tecno-consultores/*`). It exists strictly to coordinate **execution order across repos, shared contracts, cross-repo EARS specs, and suite-level release history**.

- **What LIVES here:**
  1. `ROADMAP.{md,es.md}` — Master 12-step execution queue grouped into acyclic waves (`Wave 1 → Wave 2 → Wave 3`), current active step, and next unlocked step.
  2. `CONTRACTS.{md,es.md}` — Registry of all `11` cross-repo JSON/artifact contracts, owners, consumers, freeze status, and regression guards (`R1–R6`).
  3. `CHANGELOG.{md,es.md}` — Global suite-level changelog summarizing wave closures and multi-repo governance releases.
  4. `docs/specs/ecosystem/*.spec.md` — Cross-repo EARS specifications (`REQ-NNN`) when a feature or contract spans `2+` repositories.
- **What NEVER lives here (anti-bloat vetoes):**
  - **NO product/application code** (engine belongs in `qa-testing-blueprints`, E2E testbed in `qa-11x-lab`, satellites in their own repos).
  - **NO public end-user tutorials or marketing pages** (those belong in `qa-11x-website`, the official unified suite portal).
  - **NO duplicated per-repo task checklists** (granular implementation checklists remain inside each repository's own `ROADMAP.{md,es.md}`).

---

## 2. Mandatory AI Agent Operating Protocol (Multi-Repo Sessions)

Whenever you work on any task spanning or touching the QA-11X ecosystem, follow this exact 4-step loop:

1. **Orient First (Read-Only):**
   - Read `ROADMAP.md` (`Current Status Snapshot` and `Master 12-Step Execution Queue`) to identify the **active Wave** and **next unlocked step**.
   - Never start a `Wave 2` or `Wave 3` consumer milestone before its upstream `Wave 1` / `Wave 2` producer contract passes its exit gate.
   - Read `CONTRACTS.md` before modifying any shared JSON schema, artifact path, or CLI contract.
2. **Spec Before Code (SDD / EARS — `qa-11x-spec-driven`):**
   - Every new milestone requires an `APPROVED` EARS specification (`REQ-NNN`) before writing implementation code:
     - Single-repo feature → `<repo>/docs/specs/features/<slug>.spec.md`.
     - Cross-repo contract/workflow (`2+` repos) → `qa-11x-ecosystem/docs/specs/ecosystem/<slug>.spec.md`.
3. **Execute Inside Target Repo(s) First:**
   - Implement code, embedded `tests/lab/` + unit/integration/E2E tests, and update **that repository's own** `ROADMAP.{md,es.md}`, `CHANGELOG.{md,es.md}`, and `TESTING.{md,es.md}`.
   - **Website Documentation Mirroring (Mandatory EN + ES):** Whenever end-user or architectural documentation is created or updated for any project in the suite, publish/reflect that documentation on `qa-11x-website` in **both English (`/` canonical) and Spanish (`/es/` mirror)** while respecting the site's anti-saturation Information Architecture (progressive disclosure, `0` `<form>`, `0` `v-html`, WCAG 2.1/2.2 AA).
   - Certify locally inside serialized non-root ephemeral Docker (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline) and create a clean local `git commit` (`QA-GIT-GATE-01`).
4. **Close the Loop in `qa-11x-ecosystem`:**
   - Update **only** the affected status entries in `ROADMAP.{md,es.md}` (check off completed step, update `Current Status Snapshot` and next `🟢 Ready` step), flip newly stabilized contracts to `✅ Frozen` in `CONTRACTS.{md,es.md}`, and record wave/suite milestones in `CHANGELOG.{md,es.md}`.
   - Validate `ROADMAP.{md,es.md}` with `../qa-testing-blueprints/.agents/scripts/verify_roadmap_consistency.py --workspace . --require-living-roadmap` inside pinned non-root Docker (`--network none`).
   - Stop at a clean local `git commit` — **NEVER run `git push` automatically**.

---

## 3. Non-Negotiable Ecosystem Vetoes (All 10 Repos)

1. **100% Local Sovereignty (`QA-GIT-GATE-01`) & Manual Launchpad.net `.deb` Policy:** Zero deploy/publish GitHub Actions (including **zero `.deb` build/sign/publish GitHub Actions**), zero auto-`git push`, zero write-back bots; CI is strictly verification-only. AI agents **NEVER** build/publish `.deb` packages or self-hosted APT repos (`apt.tecnoconsultores.net` permanently discarded); for Debian-targeted repos (`qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, etc.), deliver strictly verified clean payloads (`ShellCheck`/`BATS`/`Pytest` passing) plus a clear packaging manifest (files, exact target paths, octal permissions `0755`/`0644`, and `Depends`/`Recommends`/`Conflicts`) for manual packaging by the operator on **Launchpad.net**.
2. **Rule Zero & Zero `docker.sock`:** All builds/tests/linters/releases (`npmjs`, Docker Hub) execute in pinned `@sha256:` non-root ephemeral Docker serialized `1` container at a time (`QA_MAX_CONCURRENT_CONTAINERS=1`), with zero `/var/run/docker.sock` inside containers.
3. **Core Surface Caps:** Preserve `20` canonical MCP tools in `@sinfallas/mcp-qa-11x` and all `_budgets.py` cognitive limits; zero duplication between satellites and core.
4. **Privacy & Security:** Zero source-code upload/packaging in `qa-11x-hub` and `qa-11x-compliance-bundle` (`SEC-06`), strictly read-only `qa-11x-ui` (`< 2 MiB`, `1` model tool), `$0` offline default in `qa-11x-bench`.
5. **Enterprise Bilingual Governance & Website Publication:** All `10` repos target `tier: "enterprise"`, EN canonical (`*.md`) + 1:1 ES mirrors (`*.es.md`) — including Docker image directories (`README.{md,es.md}`), Pattern A Living Roadmaps, `github.com/tecno-consultores/*` canonical links, embedded offline trimodal labs (`tests/lab/` in every repo + offline image contracts in `qa-11x-lab images` & `qa-11x-fleet-sync verify-contracts`), and synchronized EN + ES publication onto `qa-11x-website` preserving `ADR-001` (`62` routes, `7` header links).
6. **Universal Dual-UX, Dual-Docs & AI Token Economy:** (a) **`QA-CLI-DUAL-UX-01`** — CLIs/wrappers offer `--help` with examples + deterministic `--json`, exit codes (`0`/`1`/`2`/`20`/`42`/`75`), stable IDs (`QA-*`/`SEC-*`), 100% non-interactive; (b) **`QA-AI-TOKEN-ECON-01`** — compact ANSI-free `--json` (`PASS <= 2 KB`, `FAIL <= 8 KB` capped via `--limit`/`truncated:true`), lean MCP `tools/list` (`<= 160c` tool, `<= 80c` param), verified in `tests/lab/`; (c) **Dual Docs** — bilingual `README.{md,es.md}` + root `llms.txt` (`<= 4 KB`) + `AGENTS.md` (`<= 8 KB`).

> **Multi-Root Workspace Note:** Keep `<workspace-root>/qa-11x-ecosystem` attached as a folder in the IDE multi-root workspace so every fresh AI chat automatically loads this `AGENTS.md`, `ROADMAP.md`, and `CONTRACTS.md` without prior conversation history.
