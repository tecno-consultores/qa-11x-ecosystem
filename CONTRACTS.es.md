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
| `.qa-11x.json` | `qa-testing-blueprints` | Los `9` repos hermanos | `3` (int) | Enum `enabled\|declined\|legacy_preserved`, `tier: "enterprise"` | 🟡 Pendiente Ola 1 (Paso 1) |
| `manifest.json` | `qa-testing-blueprints` | `website`, `lab`, `fleet-sync`, `ci-adapters` | `"1.0.0"` | `mcp_tools_catalog_sha256` + `.agents/schemas/*.schema.json` | ✅ Congelado (sync aditivo Paso 1) |
| `pr_verdict_attestation.json` | `qa-testing-blueprints` | `hub`, `compliance-bundle`, `ui`, `ci-adapters` | `1` (int) | `R1` (`manifest_sha256: string \| null`) | 🟡 Pendiente Ola 1–2 (Pasos 1, 7) |
| `*.sarif` (`.agents/{artifacts,.cache/sarif}`) | `qa-testing-blueprints` | `ci-adapters`, `compliance-bundle`, `hub`, `ui` | `"2.1.0"` | `R6` (4 niveles, ignorar `rejected`, `SEC-06`, `partialFingerprints`) | 🟡 Pendiente Ola 1–2 (Pasos 1, 5–8) |
| `session_checkpoint.json` / `certify_state.json` / `graph.json` | `qa-testing-blueprints` | `ui`, `ci-adapters` | `"1.0"` / `2` / n/a | Estabilidad aditiva solo-lectura | ✅ Congelado |
| `diagnose-session` (`case.json` / `--json`) | `qa-testing-blueprints` | `ui` | `"1.0.0"` | `R3` (`.agents/.cache/forensics/` + sobre `{report}`) | 🟡 Pendiente Ola 1–2 (Pasos 1, 8) |
| EARS `*.spec.md`, CALM, SBOM | `qa-testing-blueprints` | `compliance-bundle` | EARS / CALM / CDX | `R5` (`sbom.cyclonedx.json` + `*.cdx.json`, `calm.json` + `*.calm.json`) | 🟠 Pendiente Ola 2 (Paso 6) |
| `dist/fleet.lock.json` | `qa-11x-fleet-sync` | `hub`, `compliance-bundle`, `ci-adapters`, `core` | `"1.0"` | `R2` (`rotate → export-lock` + alineación de esquema `hub`) | 🟡 Pendiente Ola 1–2 (Pasos 2, 7) |
| `ci_gate_result.json` | `qa-11x-ci-adapters` | `compliance-bundle`, `hub`, `ui` | `"1.0.0"` | JSON escapado en Python (cero `printf` crudo) | 🟠 Pendiente Ola 2 (Paso 5) |
| `bundle-manifest.json` / OSCAL / `provenance.intoto.jsonl` | `qa-11x-compliance-bundle` | `hub` (solo manifest), auditores | `1` / `1.1.3` / in-toto v1 | Determinista `mtime=0`, `0` código fuente | 🟠 Pendiente Ola 2 (Paso 6) |
| `results.json` → `index.json` → `dist/leaderboard.json` | `qa-11x-lab` → `qa-11x-bench` | `bench`, `website` | `"1.2.0"` → `"1.0.0"` | `R4` (`arm_fingerprints` 64-hex + `selftest_passed` + `claude\|codex\|custom`) | 🟡 Pendiente Ola 1–2 (Pasos 3, 9) |

---

## 🛡️ Reglas de Compatibilidad y Evolución

- **Solo Aditivo Dentro de Mayor/Menor:** Nunca renombrar, eliminar ni cambiar el tipo escalar de campos `schema_version` existentes (`int` vs `str`) dentro de `v0.x`/`v1.x`. Todo campo nuevo usa cadenas SemVer (`"1.0.0"`).
- **Productor Primero, Consumidor Después:** Los productores publican esquemas y fixtures nominales/degradados en Ola 1 antes de que los consumidores de Ola 2 los adopten — no se requiere liberar los `10` repos el mismo día.
- **Cero Paquete Compartido en Runtime:** La paridad cross-repo se asegura mediante `.agents/schemas/*.schema.json`, fixtures embebidos en `tests/lab/` y `qa-11x-lab` `E2E-01`/`E2E-02`, preservando satélites Python 3.15 stdlib puro (`dependencies = []`) y el bundle UI `< 2 MiB`.
- **Cero Fuga de Código Fuente (`SEC-06`):** Los payloads SARIF que cruzan fronteras hacia `qa-11x-hub` o `qa-11x-compliance-bundle` eliminan `snippet`/`contextRegion`/`contents`/`rendered`, redactan secretos/PII antes del envío y fallan cerrado en servidor.
