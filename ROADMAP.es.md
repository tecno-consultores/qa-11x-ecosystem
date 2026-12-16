<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva Maestra del Ecosistema (`ROADMAP.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global de coordinación de 20 pasos para los `10` repositorios de la suite QA-11X (`Olas 1–3` / `12` pasos entregados en `v1.0.0`; `Olas 4–5` / `8` pasos planificados para `v1.1.0–v1.2.0`)  
**Ola Activa:** `Ola 4` (`Hito 4 / v1.1.0`, `3/4` pasos certificados localmente — Pasos `14–16` PASS; Paso `13` esperando confirmación de runner/modelo en vivo; `Ola 5 / v1.2.0` en cola tras Ola 4)  
**Siguiente Paso en Cola:** **Paso 13 (`4.1`) — Primer Estudio Agéntico Público de Benchmarks** (`--suite extended`, `N=12`, `runs=5`, `AB`/`BA` en `qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`, bloqueado hasta confirmación del operador sobre runner/modelo)  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial de Suite:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Cross-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo registra **únicamente olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`) del ecosistema**. Los checklists granulares de implementación permanecen dentro del `ROADMAP.{md,es.md}` propio de cada repositorio.
> 2. Al alcanzar `100%` en una ola, resume el lanzamiento de suite en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y gradúala fuera de `ROADMAP.{md,es.md}`.
> 3. **Historial Entregado (línea base `v0.1.0` + `Ola 1` Pasos 1–4 + `Ola 2` Pasos 5–9 + `Ola 3` Pasos 10–12 / Congelación Suite `v1.0.0`):** Preservado permanentemente en [CHANGELOG.es.md](CHANGELOG.es.md) y en el `CHANGELOG.es.md` de cada repositorio hermano.

---

## 🧭 Estado Actual

| Dimensión | Estado Vigente |
| :--- | :--- |
| **Ola Activa** | `Ola 4` (`Hito 4 / v1.1.0`) — Benchmarks Públicos, DX Brownfield y OSCAL Multi-Framework (en cola: `Ola 5 / v1.2.0`) |
| **Avance Global** | `15 / 20` pasos totales completados (`Olas 1–3 v1.0.0: 12/12 ✅` · `Ola 4: 3/4 🚧` · `Ola 5: 0/4 ⏳` · `11/11` contratos v1.0.0 + `3/3` extensiones aditivas offline Ola 4 Congelados · `10/10` repos `tier: "enterprise"`) |
| **Siguiente Paso Recomendado** | Confirmar runner/modelo frontier (`claude`, `codex` o `--runner custom`) para ejecutar el **Paso 13 (`4.1`)** en vivo (`--suite extended`, `N=12`, `runs=5`), cerrar Ola 4 (`4/4`) y desbloquear **Ola 5 (`Pasos 17–20`)** |
| **Artefactos Publicados en Vivo** | `@sinfallas/mcp-qa-11x@3.22.0` y `@sinfallas/qa-11x-ui@1.0.0` (EN VIVO en npmjs + Registro Oficial MCP), `sinfallas/qa-11x-hub-{api,web}:1.0.0` (`linux/amd64,linux/arm64` EN VIVO en Docker Hub), `https://qa-11x.tecnoconsultores.net/` (`v1.3.0`, `62` rutas EN/ES + `/ecosystem/` + `/benchmarks/` EN VIVO), repo Docker Hub `sinfallas/base-sast-opengrep` aprovisionado para `Paso 18` |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Cross-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 4** | Ola 4 (`v1.1.0`) — Primer Benchmark Público, Baseline Brownfield SARIF, Mutación Incremental por Graphify AST y OSCAL Multi-Framework | P1 · Depende de Suite `v1.0.0` (entregada); `Pasos 14–16` certificados localmente, `Paso 13` esperando runner en vivo | 🚧 En Progreso | 75% |
| **Hito 5** | Ola 5 (`v1.2.0`) — Migraciones PG17 Zero-Downtime (`Squawk`), SAST Semántico Offline (`OpenGrep`), Firma Asimétrica Offline (`Cosign`) y Tendencias en Hub | P1 · Depende de Ola 4 (`Paso 14` protege repos legacy para `Pasos 17–18`; `Paso 15` emite MSI para `Paso 20`; `Paso 16` alimenta OSCAL hacia `Paso 19`) | ⏳ Pendiente | 0% |

---

## 🚧 Hito 4: Ola 4 (`v1.1.0`) — Benchmarks Públicos, DX Brownfield y OSCAL Multi-Framework

**Prioridad:** P1 | **Pasos:** `13–16` (`3/4` pasos offline certificados localmente; `Paso 13` esperando confirmación de runner/modelo en vivo) | **Depende De:** Suite `v1.0.0` (`Olas 1–3`, entregada).  
**Criterios de Salida Verificables:** `qa-11x-website` `/benchmarks/` y `/es/benchmarks/` publican el primer estudio estadísticamente válido `N=12, runs=5` verificado offline vía `index_sha256`; `.agents/sarif-baseline.json` exige TTL (`<= 90d`), ratchet automático y bloqueo fail-closed de `CRITICAL`/secretos; la mutación incremental por Graphify AST corre en los stacks con mutadores con escalado fail-closed a `--full`; `qa-11x-compliance-bundle` soporta `--frameworks iso27001,soc2,eu-cra,dora|all` preservando determinismo bit-a-bit `v1.0.0` por defecto (`stig,asvs`); `20/20` tools MCP canónicos y `_budgets.py` permanecen intactos.

- [ ] **Paso 13 (`4.1`) — Primer Estudio Agéntico Público de Benchmarks (`qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`):** Ejecutar corrida A/B opt-in publicable (`--suite extended`, `N=12` tareas, `runs=5`, orden balanceado `AB`/`BA`) con `1` harness/modelo frontier principal, ingestar criptográficamente vía `./scripts/bench.sh ingest` y sincronizar offline (`index_sha256`, `0` `fetch()` en runtime) en `/benchmarks/` y `/es/benchmarks/` reemplazando el snapshot Virgen `runs: []` sin advertencias de muestra baja.
- [x] **Paso 14 (`4.2`) — Baseline Brownfield SARIF Día-1 (`qa-testing-blueprints` M45 `7648527` + `qa-11x-lab` `0c0e6e7` + `qa-11x-website` `7a823fe`):** Aprobada `m45-sarif-brownfield-baseline.spec.md`; publicados `.agents/schemas/sarif-baseline.schema.json` (`"1.0"`) y evaluadores Dual-Consumer Python/TS (`.agents/scripts/sarif_baseline.py` `100755`, `mcp-server/src/security/sarifBaseline.ts`, propagación `partialFingerprints` en `sarifIngester.ts`, `audit-cli.ts`, `certify-gate.ts`, `certify_task_completion.sh`) con TTL `<= 90d`, ratchet automático `--prune` y prohibición fail-closed de `CRITICAL`/`SEC-03`/`SEC-04`/`SEC-06`/`SEC-10`; certificado offline (`1060` Vitest, `475` Pytest, `150` BATS, `73` Karate, `certify 10/10` `100%` diff-cov, `qa-11x-lab` `cli:m45-sarif-brownfield-baseline` y `E2E-01`/`E2E-02` PASS) con `20/20` tools MCP intactas.
- [x] **Paso 15 (`4.3`) — Mutación Incremental Guiada por Graphify AST (`qa-testing-blueprints` M46 `94c1407` + `qa-11x-ui` `9872e46` + `qa-11x-lab` `c6635da` + `qa-11x-website` `92e7c0e`):** Aprobada `m46-ast-incremental-mutation.spec.md`; ampliado `select_tests_by_blast_radius.py --emit-mutation-targets --write-summary` (diff + llamadores a 1 salto, `MSI >= 80%`, auto-escalado fail-closed a `--full` ante `callers >= 5`, seguridad/auth/RLS, `graph.json` ausente/corrupto, `main`/`release/*` o `--full`), cableados `9` `Makefile.example` por stack (`QA_MUTATION_MODE=incremental|full`), publicado el esquema dedicado `.agents/schemas/mutation-summary.v1.schema.json` (`"1.0"`, emitido en `.agents/.cache/mutation_summary.json` fuera de `.agents/artifacts/` + excluido en `forensicsReader.ts` de `qa-11x-ui` según `I8`) y preservada la raíz `v1` de `pr_verdict_attestation.json` `100%` inmutable (`I1`, `HTTP 422 = 0` contra `qa-11x-hub` `v1.0.0`); certificado offline (`475` Pytest `99.27%`, `100%` diff-cov, `73/73` Karate, `qa-11x-lab` `cli:m46-ast-incremental-mutation` y `E2E-01`/`E2E-02` `16s` PASS) con `_budgets.py` intacto.
- [x] **Paso 16 (`4.4`) — Mapeos de Controles OSCAL Multi-Framework (`qa-11x-compliance-bundle` `v1.1.0` `c002514` + `qa-11x-website` `7a823fe`):** Aprobada `v110-multi-framework-oscal.spec.md`; ampliado `control_catalog.py` en Python 3.15 stdlib puro (`0` deps) con flag opt-in `--frameworks` (default `stig,asvs` bit-a-bit idéntico a `v1.0.0`; opt-in `iso27001`, `soc2`, `eu-cra`, `dora`, `all`) en `props` OSCAL `1.1.3`, `traceability-matrix.{json,csv}`, reportes bilingües y enlace OpenVEX `v0.2.0` -> `EU-CRA`/`ISO 27001 A.8.8`; certificado offline (`59/59` Pytest `98.34%`, `7/7` BATS `100%` kcov, `mutmut` `87.44%` MSI, `qa-lab` `0.11s`, `.deb v1.1.0`, `E2E-01` Etapa 4 bit-idéntico PASS) y reflejado EN/ES en `qa-11x-website`.

---

## ⏳ Hito 5: Ola 5 (`v1.2.0`) — Migraciones PG17 (`Squawk`), SAST Offline (`OpenGrep`), `Cosign` y Tendencias Hub

**Prioridad:** P1 | **Pasos:** `17–20` | **Depende De:** Hito 4 (`Ola 4`).  
**Criterios de Salida Verificables:** Reconstrucción única por lote de `sinfallas/base-python-uv:3.15` (empaquetando `squawk` + `cosign` juntos según `I6`) y la imagen dedicada non-root `sinfallas/base-sast-opengrep` registrada en `"group": "qa-11x"` (`36` imágenes) en `qa-11x-fleet-sync`; Gate 7 bloquea bloqueos/reescrituras inseguras en PG17 con sanitización SARIF `2.1.0` obligatoria `I4` (`0` snippets, URIs relativas POSIX, `partialFingerprints` 64-hex); `make qa-sast` corre offline (`--network none`) con `0` falsos positivos en escenarios Gold-Standard; los sidecars separados `.cosign.bundle` (`I1`, `--tlog-upload=false`, cero mutación de la raíz de `pr_verdict_attestation.json`/`fleet.lock.json`) verifican junto a HMAC-SHA256 `v1`; `qa-11x-hub` adopta `mutation_msi_pct`/`mutation_mode` en `ci_gate_result.json` Consumidor-Primero (`I1`) y expone tendencias temporales + insignia Cosign con `0` código fuente subido; toda doc extensa M47–M49 vive en `references/*.md`/`docs/` (techo `_budgets.py` `I3` intacto) y docs EN/ES sincronizados en `qa-11x-website`.

- [ ] **Paso 17 (`5.1`) — Guardia de Migraciones PostgreSQL 17 Zero-Downtime (`Squawk`, `sinfallas/base-python-uv:3.15` + `qa-11x-fleet-sync` + `qa-testing-blueprints` M47 + `qa-11x-lab`):** Incluir binario estático Rust `squawk` verificado por SHA-256 (MIT/Apache-2.0) junto con `cosign` en `1` sola reconstrucción por lote de `sinfallas/base-python-uv:3.15` (`I6`) rotada por `qa-11x-fleet-sync`; aprobar spec EARS; añadir `.agents/scripts/verify_pg_migration_safety.py` stdlib puro encadenado en Gate 7 (`git diff` por defecto + `--all`, `exit 20` N/A) cubriendo `.sql` puros (`--pg-version 17`) + Alembic offline (`upgrade prev:curr --sql` en `fastapi/` + respaldo AST ligero), emitiendo `.agents/.cache/sarif/squawk-migrations.sarif` sanitizado (`I4`: `2.1.0`, `0` snippets/`contextRegion`/`contents`/`rendered`, URIs relativas POSIX, `partialFingerprints` 64-hex, `SEC-06`, `0` tools MCP nuevos, docs en `references/*.md` según `I3`).
- [ ] **Paso 18 (`5.2`) — SAST Semántico Multi-Lenguaje Offline (`OpenGrep`, `sinfallas/base-sast-opengrep` + `qa-11x-fleet-sync` + `qa-testing-blueprints` M48 + `qa-11x-lab`):** Construir y certificar la imagen dedicada non-root `sinfallas/base-sast-opengrep` (repo Docker Hub aprovisionado; binario nativo Linux LGPL-2.1 + ruleset curado OWASP/ASVS offline en `/opt/opengrep-rules` para `--network none`, registrada en `"group": "qa-11x"` -> `36` imágenes en `qa-11x-fleet-sync` según `I6`); aprobar spec EARS; cablear `make qa-sast` / `run_ephemeral_qa` emitiendo `.agents/.cache/sarif/opengrep.sarif` sanitizado (`I4`: eliminar `snippet`/`contextRegion`/`contents`/`rendered`, URIs POSIX, `partialFingerprints` 64-hex, `SEC-06`, bloqueante en `tier: enterprise` con soporte Baseline del Paso 14; opt-in en `standard`; `0` falsos positivos en benchmarks Gold-Standard; docs en `references/*.md` según `I3`).
- [ ] **Paso 19 (`5.3`) — Firma Criptográfica Asimétrica Offline (`Cosign`, `sinfallas/base-python-uv:3.15` + `qa-testing-blueprints` M49 + `qa-11x-compliance-bundle` + `qa-11x-fleet-sync`):** Aprobar spec EARS; usar `cosign` offline del lote único (`--key` local + `--tlog-upload=false --offline=true`, `0` SaaS/Rekor obligatorio) emitiendo **sidecars separados `.cosign.bundle`** (`I1` — nunca mutar la raíz de `pr_verdict_attestation.json` ni `fleet.lock.json`) para artefactos DSSE/`in-toto` (`pr_verdict_attestation.json`, `provenance.intoto.jsonl`, `bundle-manifest.json`, `fleet.lock.json`) y firma OCI opcional de imágenes junto a compatibilidad total con HMAC-SHA256 `v1`.
- [ ] **Paso 20 (`5.4`) — Analítica de Tendencias e Insignia Cosign en `qa-11x-hub` (`v1.2.0`, `qa-11x-hub` + `qa-11x-ci-adapters` + `qa-11x-website`):** Aprobar spec EARS; actualizar primero esquemas Pydantic del Hub (`I1` Consumidor-Primero: Hub → `ci-gate-result.v1.schema.json` → productor `qa-11x-ci-adapters`) para ingerir `mutation_msi_pct` + `mutation_mode` (`full|incremental`) aditivos desde `ci_gate_result.json`, añadir migración Alembic PG17 RLS (aprobando `Squawk`), APIs read-only de tendencias (MTTR SARIF por `partialFingerprints`, curvas de cobertura/MSI e historial de `fleet_drift_count`), gráficas SVG puras sin CDN en Vue 3 (`0` `v-html`, WCAG 2.1 AA Oscuro/Claro, `0` código fuente subido), insignia de verificación Cosign y docs bilingües EN/ES en `qa-11x-website`.

---

## 🧪 Gobernanza de Laboratorios y E2E

- **Labs Embebidos en Satélites (`6/6`, Cero Repos `-lab` Separados):** Cada satélite implementa `tests/lab/{fixtures/{virgin,nominal,degraded},mutants,verify_lab.*}` ejecutable vía `make qa-lab` en `< 60s` offline (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, Huella Cero). Las suites de navegador/Compose se mantienen separadas en `make qa-lab-e2e` (`ui`, `bench`) y `make qa-lab-live` (`hub` `internal: true`).
- **E2E Encadenado del Ecosistema (`qa-11x-lab`):** `scenarios/23-ecosystem-e2e-golden` (`:ro`) alimenta `E2E-01` (`golden-chain-offline`, 8 pasos secuenciales orquestados desde host, `< 90s`) y `E2E-02` (`adversarial-chain-fail-closed`, verificando fallo cerrado en `R1–R6` + Huella Cero).
- **Verificación del Plano de Control (`qa-11x-ecosystem`):** Validado offline dentro de `sinfallas/base-python-uv:3.15@sha256:...` (`--network none`, `:ro`) con `verify_roadmap_consistency.py --require-living-roadmap` y comprobación de paridad bilingüe EN↔ES en los `10` repositorios.

---

## 🔗 Contratos de Integración y No-Regresión

- La matriz completa de contratos compartidos (`11` contratos, dueños, consumidores, versiones, estado de congelación y regresiones `R1–R6`) se mantiene en [CONTRACTS.es.md](CONTRACTS.es.md).
- **Política de Evolución:** Solo campos opcionales aditivos dentro de `v0.x`/`v1.x`; cero cambios de tipo escalar (`int` vs `str`) en campos `schema_version` existentes; los productores superan su compuerta de salida antes de que los consumidores adopten nuevos contratos.
- **Regla de Publicación de Documentación en el Sitio Web (EN + ES):** Cada vez que se cree o actualice documentación de usuario o arquitectura de cualquier repositorio de la suite QA-11X, debe publicarse también en `qa-11x-website` respetando el inglés (`/` canónico) y el español (`/es/` espejo), bajo la Arquitectura de Información anti-saturación definida antes del Paso 10.

---

## 📌 Acciones Manuales de Liberación del Operador y Mejoras Opcionales Pospuestas

- **Distribución Online Iniciada por el Operador (`QA-GIT-GATE-01`, Solo Manual):**
  - Todos los canales principales de la suite están **EN VIVO** (`@sinfallas/mcp-qa-11x@3.22.0` y `@sinfallas/qa-11x-ui@1.0.0` en npmjs + Registro Oficial MCP, `sinfallas/qa-11x-hub-{api,web}:1.0.0` multi-arch en Docker Hub, `qa-11x-website` `v1.3.0` en Cloudflare Pages y `10/10` tags SemVer en GitHub).
  - **Empaquetado Debian/Ubuntu Manual (Solo PPA en `Launchpad.net`):** El operador construye y publica manualmente todos los paquetes `.deb` en su PPA de **Launchpad.net** (`0` GitHub Actions para `.deb`, `0` `.deb` construidos por agentes IA, `0` repositorio APT propio — `apt.tecnoconsultores.net` descartado definitivamente). Los repositorios destinados a Debian (`qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, etc.) entregan únicamente **payloads limpios verificados** (pasando `ShellCheck`/`BATS`/`Pytest`) y un **manifiesto claro de empaquetado** (archivos, rutas destino exactas `/usr/bin/...` y `/usr/share/...`, permisos octales `0755`/`0644` y `Depends`/`Recommends`/`Conflicts`).
  - `qa-11x-fleet-sync`: ejecutar rotación viva multi-repo (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) cuando se reconstruyan imágenes base.
- **Espejo en GitLab para CI Components:** Mantener un espejo de solo lectura de `tecno-consultores/qa-11x-ci-adapters` en GitLab (p. ej. `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) para el catálogo público de GitLab CI/CD.
- **Workspace Multi-Root en el IDE:** Añadir `<workspace-root>/qa-11x-ecosystem` como carpeta del workspace en el IDE para que toda nueva sesión IA cargue `AGENTS.md` automáticamente.
- **Mejoras Opcionales Pospuestas (Post-`v1.0.0`, Opt-In):**
  - Perfil de organización `tecno-consultores/.github` (`profile/README.md`) apuntando a `qa-11x-website` y `qa-11x-ecosystem`.
  - Payload verificado + manifiesto Launchpad.net opcional solo para el cliente `qa-11x-hub-ingest` (`scripts/hub-ingest.sh` + `hub_ingest_client.py`, mientras el servidor Hub se distribuye por Docker Hub).
  - Utilidades opcionales locales `docker-qa/` en `qa-11x-fleet-sync` (`audit-sources`, `--include-matrix`, `--offline-trivy-db`, `--report-md`) y script opcional solo lectura `scripts/ecosystem-status.py` (Docker offline).

---

## 🚫 Fuera de Alcance / Decisiones de No-Hacer

- **Sin Código de Producto ni Checklists Duplicados en `qa-11x-ecosystem`:** Las tareas granulares viven en el `ROADMAP.{md,es.md}` propio de cada repositorio; los tutoriales y guías de instalación de usuario final viven en `qa-11x-website`.
- **Sin Instalador Remoto Global `curl | bash`:** Contradice la seguridad de cadena de suministro de QA-11X; la distribución usa canales nativos verificados (`npmjs` + MCP Registry, Docker Hub multi-arch, plantillas Git SHA-40 y paquetes `.deb` empaquetados manualmente por el operador en **Launchpad.net PPA** a partir de payloads/manifiestos verificados).
- **Sin CI de Despliegue/Publicación Automática (`QA-GIT-GATE-01`), Sin GitHub Actions para `.deb`, Sin `.deb` Construidos por IA, Sin Repositorio APT Propio (`apt.tecnoconsultores.net`), Sin Nueva Imagen OCI para `ci-adapters`, Sin Empaquetado PyPI para `fleet-sync`/`compliance-bundle`, Sin `.deb` para `qa-11x-bench` y Sin Nuevas Tools MCP Más Allá de `20`.**
