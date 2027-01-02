<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🔐 Registro de Contratos Compartidos (`CONTRACTS.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CONTRACTS.md) · **Español (Espejo 1:1)**

**Alcance:** Fuente única de verdad que rastrea los `11` esquemas/artefactos cross-repo, dueños, consumidores, estado de congelación y las `6` regresiones de interoperabilidad `v0.1.0` (`R1–R6`) en toda la suite QA-11X.  
**Cola de Ejecución:** [ROADMAP.es.md](ROADMAP.es.md)

---

## 📋 Matriz Maestra de Contratos Compartidos

Leyenda de estado: `🟡 Pendiente Ola 1` · `🟠 Pendiente Ola 2` · `✅ Congelado` (JSON Schema publicado, pruebas productor y consumidor en verde).

| Contrato / Artefacto | Dueño (Owner) | Consumidores | Versión Objetivo | Regresión Cubierta | Estado |
| :--- | :--- | :--- | :---: | :---: | :---: |
| `.qa-11x.json` | `qa-testing-blueprints` | Los `9` repos hermanos | `3` (int) | Enum `enabled\|declined\|legacy_preserved`, `tier: "enterprise"` | ✅ Congelado (`10/10` repos enterprise) |
| `manifest.json` | `qa-testing-blueprints` | `website`, `lab`, `fleet-sync`, `ci-adapters` | `"1.0.0"` | `mcp_tools_catalog_sha256` + `mcp_tools_schema_sha256` + `9` `.agents/schemas/*.schema.json` (`361` artefactos, `18` stacks, `52` reglas estáticas) | ✅ Congelado (`v3.33.0`) |
| `pr_verdict_attestation.json` | `qa-testing-blueprints` | `hub`, `compliance-bundle`, `ui`, `ci-adapters`, `ops-11x` (`tecno-consultores/ops-11x`) | `1` (int) | `R1` (`manifest_sha256: string \| null`) + raíz inmutable `I1` + enum congelado `"APTO PARA MERGE"\|"BLOQUEADO"`, `attestation_sha256`, `worktree_clean`, `.hmac`/`.cosign.bundle` (`HTTP 422 = 0`) | ✅ Congelado (`ef1be4c`, `bddd6ea`) |
| `*.sarif` (`.agents/{artifacts,.cache/sarif}`) | `qa-testing-blueprints` | `ci-adapters`, `compliance-bundle`, `hub`, `ui` | `"2.1.0"` | `R6` (4 niveles, ignorar `rejected`, `SEC-06`/`I4` sin snippets incl. `Squawk`, `OpenGrep` y `codeFlows`/`threadFlows` sanitizados `5/3/32`, `partialFingerprints`) | ✅ Congelado (`ef1be4c`, `bddd6ea`) |
| `session_checkpoint.json` / `certify_state.json` / `graph.json` | `qa-testing-blueprints` | `ui`, `ci-adapters` | `"1.0"` / `2` / n/a | Estabilidad aditiva solo-lectura | ✅ Congelado |
| `diagnose-session` (`case.json` / `--json`) | `qa-testing-blueprints` | `ui` | `"1.0.0"` | `R3` (`.agents/.cache/forensics/` + sobre `{report}`) | ✅ Congelado (Pasos 1, 8 `6d8840d`) |
| EARS `*.spec.md`, CALM, SBOM | `qa-testing-blueprints` | `compliance-bundle` | EARS / CALM / CDX | `R5` (`sbom.cyclonedx.json` + `*.cdx.json`, `calm.json` + `*.calm.json`) | ✅ Congelado (Paso 6 `a8bf714`) |
| `dist/fleet.lock.json` (+ `.sha256`/`.hmac`/`.cosign.bundle`) | `qa-11x-fleet-sync` | `hub`, `compliance-bundle`, `ci-adapters`, `core` (`doctor --fleet-lock`), `ops-11x` (`tecno-consultores/ops-11x`) | `"1.0"` (`53` imgs: `29` `qa-11x` + `16` `third-party` + `8` `ops-11x`) | `R2` (`rotate → export-lock`, `certified: true`, `--group ops-11x` `8` digests reales, Hub `1.2.2` + `base-python-poetry:3.15` + `base-sast-opengrep` + `base-opentofu:1.13` + `base-terraform:1.17` + `base-c-cpp:{15,14,13}` + `base-linux-kernel:{15,14,13}` + `base-ops-11x`, sidecars `.sha256`/`.hmac`/`.cosign.bundle` y `doctor --fleet-lock`) | ✅ Congelado `v1.1.0` (`527d2a7`, `bddd6ea`) |
| `ci_gate_result.json` (+ `schemas/*.v1*.schema.json`) | `qa-11x-ci-adapters` | `compliance-bundle`, `hub`, `ui` | `"1.0.0"` | JSON escapado en Python + `4` esquemas Draft 2020-12 congelados + GitLab SAST `15.2.5` + `jenkins\|circleci\|buildkite` + `mutation_msi_pct`/`mutation_mode` aditivos | ✅ Congelado `v1.1.0` (`c7b3f1a`, `bddd6ea`) |
| `bundle-manifest.json` / OSCAL / `provenance.intoto.jsonl` | `qa-11x-compliance-bundle` | `hub` (solo manifest), auditores | `1` / `1.1.3` / in-toto v1 | Determinista `mtime=0`, `0` código fuente, `3` esquemas congelados, `--frameworks` + sidecars detached `.cosign.bundle` | ✅ Congelado `v1.2.0` (`7d198e0`, `bddd6ea`) |
| `results.json` → `index.json` → `dist/leaderboard.json` | `qa-11x-lab` → `qa-11x-bench` | `bench`, `website` | `"1.2.0"` → `"1.0.0"` | `R4` (`arm_fingerprints` 64-hex + `selftest_passed` + `claude\|codex\|gemini\|custom` + `2` `schemas/` congelados) | ✅ Congelado `v1.0.0` (`235989a`, `988cc6e`, `c8838eb`) |

> **Contratos API y de Plugin Congelados en Ola 5 `v1.2.0` (Certificados en `qa-11x-lab` `bddd6ea`):**
> - **`qa-11x-hub` (`6e62c73`, `v1.2.0`):** `docs/schemas/openapi-v1.json` congelado (`v1.2.0`), `11` tablas PG17 `FORCE RLS` (migración `0003` certificada por Squawk), checkpoint WORM `GET /api/v1/audit-log/checkpoint`, APIs solo-lectura de tendencias `GET /api/v1/trends/{summary,sarif-mttr,coverage-msi,fleet-drift}`, verificación offline pure-Python Cosign (`POST /api/v1/repositories/{repo_id}/cosign-key` rechazando claves privadas con HTTP `422` `SEC-06`), gráficas SVG puras sin CDN en Vue 3 y `0` código fuente subido.
> - **`qa-11x-ui` (`8dba615`, `v1.1.0`):** Esquemas Draft 2020-12 congelados `schemas/sep1865-server-contract.v1.schema.json` y `schemas/antigravity-plugin.v1.schema.json` (`593.10 kB < 2 MiB`, estrictamente `1` tool de modelo `open_qa11x_studio`, `5` cargadores `app_*`, `4` pestañas, `_meta.ui.csp` vacío) con píldoras solo-lectura de baseline SARIF, resumen de mutación AST e insignias de sidecar Cosign.
> - **`ops-11x` (`tecno-consultores/ops-11x`, Puente de Interoperabilidad Hermano Ola 5.5 `C-01`):** Consumidor hermano desacoplado registrado (`0` acoplamiento en runtime) de (a) `pr_verdict_attestation.json` v1 exigiendo el enum congelado `"APTO PARA MERGE"|"BLOQUEADO"` (rechazando `"CERTIFIED_CLEAN"`), `attestation_sha256` canónico, `worktree_clean: true`, rechazo de claves duplicadas y sidecars `.hmac`/`.cosign.bundle`; y (b) `dist/fleet.lock.json` v`"1.0"` exigiendo `certified: true`, `--group ops-11x` (`8` digests reales incl. `sinfallas/base-ops-11x:2.1.1` multi-arch) y sidecars `.sha256`/`.hmac`/`.cosign.bundle` — certificado extremo a extremo vía Etapa 9 (`ops-11x`) en `qa-11x-lab` `E2E-01`/`E2E-02`.

---

## 🧩 Extensiones Aditivas (`Olas 4–5`, `v1.1.0–v1.2.0`)

Todas las extensiones post-`v1.0.0` son estrictamente **aditivas y retrocompatibles** con los `11/11` contratos `v1.0.0` congelados arriba:

| Extensión | Dueño (Owner) | Consumidores | Ola | Estado y Garantía de Compatibilidad |
| :--- | :--- | :--- | :---: | :--- |
| `.agents/schemas/sarif-baseline.schema.json` (`"1.0"`) | `qa-testing-blueprints` | `certify`, `qa-11x-lab`, `qa-11x-ui` | Ola 4 (`Paso 14`) | **✅ Congelado (`7648527`, `8dba615`, `bddd6ea`):** `.agents/sarif-baseline.json` opt-in; TTL `<= 90d`, ratchet `--prune`, prohibición fail-closed de `CRITICAL`/`SEC-03`/`SEC-04`/`SEC-06`/`SEC-10`. |
| `.agents/schemas/mutation-summary.v1.schema.json` (`"1.0"`) → `ci_gate_result.json` | `qa-testing-blueprints` / `qa-11x-ci-adapters` | `qa-11x-hub`, `qa-11x-ui` | Ola 4 (`Paso 15`) → Ola 5 (`Paso 20`) | **✅ Congelado (`94c1407`, `6e62c73`, `c7b3f1a`, `8dba615`):** Artefacto dedicado `.agents/.cache/mutation_summary.json` (`"1.0"`, `I8`) manteniendo `100%` inmutable la raíz `v1` de `pr_verdict_attestation.json` (`I1`); `mutation_msi_pct`/`mutation_mode` propagados Consumidor-Primero en Hub `v1.2.0`, `ci-adapters v1.1.0` y `ui v1.1.0`. |
| Props OSCAL multi-framework (`--frameworks iso27001,soc2,eu-cra,dora\|all`) | `qa-11x-compliance-bundle` | Auditores, `qa-11x-website` | Ola 4 (`Paso 16`) | **✅ Congelado `v1.1.0` (`c002514`, `7d198e0`):** El valor por defecto `--frameworks stig,asvs` preserva bit-a-bit la salida `v1.0.0`; enlaza OpenVEX (`v0.2.0`) con `EU-CRA`/`ISO 27001 A.8.8`. |
| Nuevos productores SARIF `2.1.0` (`squawk-migrations.sarif`, `opengrep.sarif`) | `qa-testing-blueprints` | `ci-adapters`, `compliance-bundle`, `hub`, `ui` | Ola 5 (`Pasos 17–18`) | **✅ Congelado (`ef1be4c`, `bddd6ea`):** `_sarif_sanitizer.py` compartido exige sanitización `I4` SARIF `2.1.0` (`0` snippets/`contextRegion`/`contents`/`rendered`, URIs relativas POSIX, `partialFingerprints.primaryLocationLineHash` 64-hex, 4 niveles `R6`, `SEC-06`) antes de escribir `.agents/.cache/sarif/`; `0` FP en Gold-Standard. |
| Sidecar asimétrico offline `Cosign` (`.cosign.bundle`, `--tlog-upload=false`) | `qa-testing-blueprints` / `compliance-bundle` / `fleet-sync` | `qa-11x-hub`, `qa-11x-ui`, `ops-11x`, auditores | Ola 5 (`Pasos 19–20`) | **✅ Congelado (`ef1be4c`, `7d198e0`, `527d2a7`, `6e62c73`, `8dba615`):** Solo sidecars separados `.cosign.bundle` (`I1`: cero mutación de la raíz de `pr_verdict_attestation.json`/`fleet.lock.json`) junto a HMAC-SHA256 `v1`; verificación offline pure-Python en Hub `v1.2.0` y `ops-11x`, `0` dependencia de SaaS/Rekor. |
| Laboratorio embebido offline `QA-LAB-11X-STD` (`tests/lab/scenarios/NN-*/expected-findings.json`, `"1.0.0"`) | `qa-testing-blueprints` | Los `9` repos QA-11X | Ola 6 (Endurecimiento Auditoría) | **✅ Congelado (`2026-12-22`):** Laboratorio estandarizado trimodal + trampas (`45` escenarios en `9/9` repos), `--scenario`/`--json` (`<= 2 KB` PASS), `forbid_silent_skip: true`, `zero_footprint_sha256: true` y materialización solo en `/tmp` de `graph.fixture.json` preservando `qa-11x-lab/scenarios/01..25`. |
| Backlog Aditivo Post-Ola-6 (`codeFlows`, paridad `gemini` R4 + `PCG32`/Inspect, GitLab `15.2.5` + `jenkins\|circleci\|buildkite`, `fleet-sync` air-gap/audit/strict, Launchpad `qa-11x-hub-ingest`, `ecosystem-status.py`) | `blueprints` / `ui` / `lab` / `bench` / `ci-adapters` / `fleet-sync` / `hub` / `ecosystem` | Cross-repo | Ola Backlog (`v1.3.0`) | **✅ Congelado (`2026-12-24`):** Estrictamente aditivo sobre esquemas congelados: `codeFlows` SARIF sin código (`5/3/32`), `"gemini"` añadido a los esquemas `R4` `1.0.0`, plantillas Verification-Only Jenkins/CircleCI/Buildkite y GitLab `15.2.5` por defecto, Trivy offline/`audit-sources`/`rotate --strict --report-md`, payload manual Launchpad `qa-11x-hub-ingest` y `scripts/ecosystem-status.py` solo lectura. |

---

## 🛡️ Reglas de Compatibilidad y Evolución

- **Solo Aditivo Dentro de Mayor/Menor:** Nunca renombrar, eliminar ni cambiar el tipo escalar de campos `schema_version` existentes (`int` vs `str`) dentro de `v0.x`/`v1.x`. Todo campo nuevo usa cadenas SemVer (`"1.0.0"`).
- **Productor Primero, Consumidor Después:** Los productores publican esquemas y fixtures nominales/degradados en Ola 1 antes de que los consumidores de Ola 2 los adopten — no se requiere liberar los `10` repos el mismo día.
- **Cero Paquete Compartido en Runtime:** La paridad cross-repo se asegura mediante `.agents/schemas/*.schema.json`, fixtures embebidos en `tests/lab/` y `qa-11x-lab` `E2E-01`/`E2E-02`, preservando satélites Python 3.15 stdlib puro (`dependencies = []`) y el bundle UI `< 2 MiB`.
- **Cero Fuga de Código Fuente (`SEC-06`):** Los payloads SARIF que cruzan fronteras hacia `qa-11x-hub` o `qa-11x-compliance-bundle` eliminan `snippet`/`contextRegion`/`contents`/`rendered`, redactan secretos/PII antes del envío y fallan cerrado en servidor.

---

## 🔎 Punteros Verificados de Causa Raíz `v0.1.0` (`R1–R6`)

Desajustes de interoperabilidad verificados en código durante la auditoría inicial del ecosistema para que las nuevas sesiones puedan corregirlos directamente sin volver a escanear los `9` repositorios:

| ID | Archivo(s) Productor | Archivo(s) Consumidor | Causa Raíz y Corrección Requerida |
| :---: | :--- | :--- | :--- |
| **R1** | `qa-testing-blueprints/.agents/scripts/generate_pr_verdict.py` | `qa-11x-hub/backend/src/qa_hub/domain/attestation.py` | El productor emite `"manifest_sha256": null` en repos sin `manifest.json`; Hub usa `extra="forbid"` exigiendo `str` 64-hex → admitir `str \| None` en Hub y codificarlo en `pr-verdict-attestation.v1.schema.json`. |
| **R2** | `qa-11x-fleet-sync/src/fleet_sync/{lockfile,rotator,cert_cache}.py` | `qa-11x-hub/backend/src/qa_hub/domain/fleet_lock.py` | `rotator.py` reescribe `fleet-manifest.json` invalidando `fleet-certification.json` (`certified: false`); Hub (`extra="forbid"`) espera `{fleet_version, generated_at_utc, images[].status}` en vez del esquema `"1.0"` de `fleet-sync` (HTTP 422) → re-anclar en `rotator.py` y migrar Hub (manteniendo legacy deprecado 1 minor). |
| **R3** | `qa-testing-blueprints/mcp-server/src/cli/{commandCatalog,diagnose-session}.ts` | `qa-11x-ui/src/server/readers/forensicsReader.ts` | El productor escribe `{redact, report}` en `.agents/.cache/forensics/case.json`; UI solo escanea `.agents/artifacts/` esperando campos en raíz → añadir `schema_version: "1.0.0"` en el núcleo y actualizar UI para escanear `.agents/.cache/forensics/` y desempaquetar `{report}`. |
| **R4** | `qa-11x-lab/benchmarks/agentic/{run,isolation}.mjs` | `qa-11x-bench/src/{validator,stats,renderer}.ts` | Lab omite `selftest_passed`/`started_at`/`arm_fingerprints` en raíz, emite `'baseline-none'` y hashes truncados a 16-hex; Bench exige 64-hex y lista `'gemini'` fantasma → subir Lab a `results.json` `"1.2.0"` (64-hex + campos raíz) y congelar `runner` en `claude \| codex \| custom`. |
| **R5** | `qa-testing-blueprints/scripts/generar-sbom-cyclonedx.sh` | `qa-11x-compliance-bundle/src/compliance_bundle/_collect_calm_supply.py` | El núcleo emite `sbom.cyclonedx.json`; Compliance Bundle solo busca `*.cdx.json` (`SBOMs=0` silencioso) → aceptar `{sbom.cyclonedx.json, *.cdx.json}` y `{calm.json, *.calm.json}`. |
| **R6** | `qa-testing-blueprints/mcp-server/src/utils/sarifFormatter.ts` | `qa-11x-hub/.../sarif.py`, `qa-11x-ui/.../sarifReader.ts`, `qa-11x-ci-adapters/core/sarif_to_ci.py`, `qa-11x-compliance-bundle/.../_collect_sarif_specs.py` | Divergencia semántica 4-vías: Hub cuenta `status: "rejected"` como suprimido y hace `float()` sin guardia; UI y CI Adapters invierten CVSS vs `properties.severity`; Compliance Bundle emite 5 niveles (`INFO`) → emitir `partialFingerprints` en el núcleo y alinear los `4` consumidores a un perfil único de 4 niveles ignorando `status: "rejected"`. |
