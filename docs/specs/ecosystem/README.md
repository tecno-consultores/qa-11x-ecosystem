<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 📐 Cross-Repo EARS Specifications (`docs/specs/ecosystem/`)

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](README.es.md)

## Authoring Policy (`qa-11x-spec-driven`)

- **Cross-Repo Features (`2+` repositories):** Author `APPROVED` EARS specifications (`REQ-NNN`) here under `docs/specs/ecosystem/<wave>-<slug>.spec.md` before writing code (for example, `wave1-shared-contracts-r1-r6.spec.md` or `wave3-ecosystem-e2e-golden-chain.spec.md`).
- **Single-Repo Features:** Author `APPROVED` EARS specifications inside the owning repository at `<repo>/docs/specs/features/<slug>.spec.md`.
- **Just-In-Time Discipline:** Author specs strictly for the **active Wave** (`Wave 1–3` complete; future post-`v1.0.0` waves author specs just-in-time before implementation).

## Active Specifications Index

| Spec ID | File | Scope (Repos) | Wave | Status |
| :--- | :--- | :--- | :---: | :---: |
| `SPEC-ECOSYSTEM-WAVE1-SHARED-CONTRACTS` | [`wave1-shared-contracts.spec.md`](wave1-shared-contracts.spec.md) | All `10` repos (`R1–R6`, Rule Zero, QA-11X pyramid, labs & docs) | Wave 1 | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-WAVE3-STEP12-V100-FREEZE` | [`wave3-step12-v100-freeze.spec.md`](wave3-step12-v100-freeze.spec.md) | All `10` repos (`M44 doctor --fleet-lock`, Hub `v1.0.0` Docker Hub + WORM checkpoint, `35`-image Fleet Sync, satellite `v1.0.0` schema freezes, Lab E2E & EN/ES portal mirror) | Wave 3 (Step 12) | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-WAVE4-V110` | [`wave4-v110-adoption-and-compliance.spec.md`](wave4-v110-adoption-and-compliance.spec.md) | `qa-11x-ecosystem`, `qa-testing-blueprints`, `qa-11x-compliance-bundle`, `qa-11x-lab`, `qa-11x-bench`, `qa-11x-website` (`Steps 13–16`: Public Benchmarks, M45 SARIF Baseline, M46 AST Incremental Mutation, Multi-Framework OSCAL `v1.1.0`) | Wave 4 (`v1.1.0`) | ✅ CLOSED (`3/3` Offline Certified; Step 13 Deferred — External Runner/Quota Requirements Not Met) |
| `SPEC-ECOSYSTEM-WAVE5-V120` | [`wave5-v120-sast-signing-and-trends.spec.md`](wave5-v120-sast-signing-and-trends.spec.md) | All `10` repos + `2` Docker base images (`Steps 17–20`: M47 Squawk PG17 Gate 7, M48 OpenGrep offline SAST, M49 offline Cosign detached sidecars, Hub `v1.2.0` SVG trends/Cosign, `ci-adapters v1.1.0`, `ui v1.1.0`, `36`-image fleet, `15`-image Lab E2E & EN/ES portal mirror) | Wave 5 (`v1.2.0`) | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-AI-TOKEN-ECONOMY` | [`mandate5-ai-token-economy.spec.md`](mandate5-ai-token-economy.spec.md) | All `10` repos (`QA-AI-TOKEN-ECON-01`: Pass-Quiet `<= 2 KB` / Fail-Verbose `<= 8 KB` compact ANSI-free `--json`, lean MCP `tools/list` `<= 22.5 KB full / <= 14.3 KB core / <= 4 KB ui`, `10/10` `llms.txt <= 4 KB` + `AGENTS.md <= 8 KB`, `18-ai-token-economy.md`, offline lab gates & EN/ES portal mirror) | Mandate #5 | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-WAVE55-V121` | [`wave55-ecosystem-hardening.spec.md`](wave55-ecosystem-hardening.spec.md) | All `10` QA-11X repos + sister `ops-11x` (`Steps 21–24`, `23/23` consensus remediation blocks: `ops-11x` crypto bridge & Stage 9, Producer-First fail-closed Cosign, OpenGrep `CRITICAL`/secret baseline, Pure Thin-Repo, Dual-Consumer `boundaries`, Hub prod hardening + `7` real `ops-11x` digests, Launchpad `MANIFEST.json`, `fleet-sync` Anti-SSRF, `@sinfallas/mcp-ops-11x`, `pumba` chaos isolation, L08 Mutation before monolith splits & `9/9` AST refresh) | Wave 5.5 (`v1.2.1` + `ops-11x v1.0.1`) | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-V130-BACKLOG-AND-STATUS` | [`v130-ecosystem-status-and-backlog.spec.md`](v130-ecosystem-status-and-backlog.spec.md) | `8` QA-11X repos (`codeFlows` sanitizer & UI viewer, native `gemini` + `B=10000`/PCG32/Inspect, GitLab SAST `15.2.5` + Jenkins/CircleCI/Buildkite, `fleet-sync` offline Trivy & `audit-sources`/`--strict`/`--report-md`, Launchpad `qa-11x-hub-ingest`, read-only `scripts/ecosystem-status.py`) | Backlog Wave (`v1.3.0`) | ✅ APPROVED & CERTIFIED |
