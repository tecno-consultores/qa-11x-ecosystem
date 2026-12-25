<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 📐 Especificaciones EARS Cross-Repo (`docs/specs/ecosystem/`)

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](README.md) · **Español (Espejo 1:1)**

## Política de Autoría (`qa-11x-spec-driven`)

- **Funcionalidades Cross-Repo (`2+` repositorios):** Redactar especificaciones EARS `APPROVED` (`REQ-NNN`) aquí bajo `docs/specs/ecosystem/<ola>-<slug>.spec.md` antes de escribir código (por ejemplo, `wave1-shared-contracts-r1-r6.spec.md` o `wave3-ecosystem-e2e-golden-chain.spec.md`).
- **Funcionalidades de Un Solo Repo:** Redactar especificaciones EARS `APPROVED` dentro del repositorio dueño en `<repo>/docs/specs/features/<slug>.spec.md`.
- **Disciplina Just-In-Time:** Redactar specs estrictamente para la **Ola activa** (`Olas 1–3` completadas; futuras olas post-`v1.0.0` redactan specs justo a tiempo antes de implementar).

## Índice de Especificaciones Activas

| ID de Spec | Archivo | Alcance (Repos) | Ola | Estado |
| :--- | :--- | :--- | :---: | :---: |
| `SPEC-ECOSYSTEM-WAVE1-SHARED-CONTRACTS` | [`wave1-shared-contracts.spec.md`](wave1-shared-contracts.spec.md) | Los `10` repos (`R1–R6`, Rule Zero, pirámide QA-11X, labs y docs) | Ola 1 | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-WAVE3-STEP12-V100-FREEZE` | [`wave3-step12-v100-freeze.spec.md`](wave3-step12-v100-freeze.spec.md) | Los `10` repos (`M44 doctor --fleet-lock`, Hub `v1.0.0` Docker Hub + checkpoint WORM, Fleet Sync `35` imágenes, congelación `v1.0.0` de satélites, Lab E2E y espejo EN/ES en portal) | Ola 3 (Paso 12) | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-WAVE4-V110` | [`wave4-v110-adoption-and-compliance.spec.md`](wave4-v110-adoption-and-compliance.spec.md) | `qa-11x-ecosystem`, `qa-testing-blueprints`, `qa-11x-compliance-bundle`, `qa-11x-lab`, `qa-11x-bench`, `qa-11x-website` (`Pasos 13–16`: Benchmarks Públicos, Baseline SARIF M45, Mutación Incremental AST M46, OSCAL Multi-Framework `v1.1.0`) | Ola 4 (`v1.1.0`) | ✅ CLOSED (`3/3` Offline Certificados; Paso 13 Diferido — Requerimientos Externos de Runners/Cuota No Disponibles) |
| `SPEC-ECOSYSTEM-WAVE5-V120` | [`wave5-v120-sast-signing-and-trends.spec.md`](wave5-v120-sast-signing-and-trends.spec.md) | Los `10` repos + `2` imágenes base Docker (`Pasos 17–20`: M47 Squawk PG17 Gate 7, M48 OpenGrep SAST offline, M49 Cosign sidecars offline, Hub `v1.2.0` tendencias SVG/Cosign, `ci-adapters v1.1.0`, `ui v1.1.0`, flota `36` imágenes, Lab `15` imágenes E2E y espejo EN/ES en portal) | Ola 5 (`v1.2.0`) | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-AI-TOKEN-ECONOMY` | [`mandate5-ai-token-economy.spec.md`](mandate5-ai-token-economy.spec.md) | Los `10` repos (`QA-AI-TOKEN-ECON-01`: `--json` compacto sin ANSI Pass-Quiet `<= 2 KB` / Fail-Verbose `<= 8 KB`, `tools/list` MCP `<= 22.5 KB full / <= 14.3 KB core / <= 4 KB ui`, `10/10` `llms.txt <= 4 KB` + `AGENTS.md <= 8 KB`, `18-ai-token-economy.md`, compuertas `qa-lab` offline y espejo EN/ES en portal) | Mandato #5 | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-WAVE55-V121` | [`wave55-ecosystem-hardening.spec.md`](wave55-ecosystem-hardening.spec.md) | Los `10` repos QA-11X + hermano `ops-11x` (`Pasos 21–24`, `23/23` bloques consensuados: puente criptográfico `ops-11x` y Etapa 9, Cosign fail-closed Producer-First, OpenGrep `CRITICAL`/secretos no congelables, Thin-Repo puro, `boundaries` Dual-Consumer, hardening prod Hub + `7` digests reales `ops-11x`, Launchpad `MANIFEST.json`, Anti-SSRF `fleet-sync`, `@sinfallas/mcp-ops-11x`, aislamiento `pumba`, L08 Mutación antes de trocear monolitos y refresco `9/9` AST) | Ola 5.5 (`v1.2.1` + `ops-11x v1.0.1`) | ✅ APPROVED & CERTIFIED |
| `SPEC-ECOSYSTEM-V130-BACKLOG-AND-STATUS` | [`v130-ecosystem-status-and-backlog.spec.md`](v130-ecosystem-status-and-backlog.spec.md) | `8` repos QA-11X (sanitizador y visor UI `codeFlows`, driver nativo `gemini` + `B=10000`/PCG32/Inspect, GitLab SAST `15.2.5` + Jenkins/CircleCI/Buildkite, `fleet-sync` Trivy offline + `audit-sources`/`--strict`/`--report-md`, Launchpad `qa-11x-hub-ingest` y `scripts/ecosystem-status.py` solo lectura) | Ola Backlog (`v1.3.0`) | ✅ APPROVED & CERTIFIED |
