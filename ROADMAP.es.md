<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva Maestra del Ecosistema (`ROADMAP.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global de coordinación de 24 pasos para los `10` repositorios de la suite QA-11X + interoperabilidad hermana con `ops-11x` (`Olas 1–3` / `12` pasos entregados en `v1.0.0`; `Ola 4` / `3/4` pasos offline certificados en `v1.1.0`; `Ola 5` / `4/4` pasos graduados en `v1.2.0`; `Ola 5.5` / `4` pasos de estabilización aprobados para `v1.2.1` + `ops-11x v1.0.1`)  
**Ola Activa:** `Ola 5.5` (`Hito 5.5 / v1.2.1` + `ops-11x v1.0.1`, `0/4` `🟢 Listo`, `SPEC-ECOSYSTEM-WAVE55-V121` `APPROVED`) · `Ola 4` (`3/4` pasos offline PASS; Paso `13` pospuesto esperando confirmación de runner en vivo)  
**Siguiente Paso en Cola:** **Paso 21 (`5.5.1`) — Lote 1 `CRITICAL` Seguridad y Contratos Cross-Repo (`C-03` → `C-01` → `C-02` Producer-First)** (`qa-testing-blueprints`, `ops-11x`, `qa-11x-ci-adapters`, `qa-11x-lab`, `qa-11x-hub`, `qa-11x-ui`, `qa-11x-fleet-sync`, `qa-11x-ecosystem`)  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial de Suite:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Cross-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo registra **únicamente olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`) del ecosistema**. Los checklists granulares de implementación permanecen dentro del `ROADMAP.{md,es.md}` propio de cada repositorio.
> 2. Al alcanzar `100%` en una ola, resume el lanzamiento de suite en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y gradúala fuera de `ROADMAP.{md,es.md}`.
> 3. **Historial Entregado (línea base `v0.1.0` + `Olas 1–3` Pasos 1–12 / Suite `v1.0.0` + `Ola 5` Pasos 17–20 / Suite `v1.2.0`):** Preservado permanentemente en [CHANGELOG.es.md](CHANGELOG.es.md) y en el `CHANGELOG.es.md` de cada repositorio hermano.

---

## 🧭 Estado Actual

| Dimensión | Estado Vigente |
| :--- | :--- |
| **Ola Activa** | `Ola 5.5` (`Hito 5.5 / v1.2.1` + `ops-11x v1.0.1`) — Estabilización de Interoperabilidad y Hardening de los 11 Repos (`0/4` `🟢 Listo`, `SPEC-ECOSYSTEM-WAVE55-V121` `APPROVED`); `Paso 13` en vivo de `Ola 4` sigue pospuesto esperando confirmación de runner |
| **Avance Global** | `19 / 24` pasos totales completados (`Olas 1–3 v1.0.0: 12/12 ✅` · `Ola 4: 3/4 🚧` · `Ola 5 v1.2.0: 4/4 ✅ Graduada` · `Ola 5.5 v1.2.1: 0/4 ⏳ Aprobada` · `11/11` contratos v1.0.0 + `5/5` extensiones aditivas Olas 4–5 Congeladas · `10/10` repos `tier: "enterprise"` + `llms.txt <= 4 KB`) |
| **Siguiente Paso Recomendado** | Ejecutar el **Paso 21 (`5.5.1`)** Lote 1 `CRITICAL` (`C-03` OpenGrep/SARIF → `C-01` puente criptográfico `ops-11x` y Etapa 9 → `C-02` Cosign fail-closed Producer-First) según [`wave55-ecosystem-hardening.spec.md`](docs/specs/ecosystem/wave55-ecosystem-hardening.spec.md) |
| **Artefactos Publicados en Vivo** | `@sinfallas/mcp-qa-11x@3.23.1` y `@sinfallas/qa-11x-ui@1.1.0` (npmjs + Registro Oficial MCP EN VIVO), `sinfallas/qa-11x-hub-api:1.2.0@sha256:57ad64f6...` y `sinfallas/qa-11x-hub-web:1.2.0@sha256:785a94d9...` (Docker Hub multi-arch `amd64`/`arm64` EN VIVO), `sinfallas/base-python-uv:3.15@sha256:b7b2fe03...` (`squawk`+`cosign`+`zizmor` EN VIVO), `sinfallas/base-sast-opengrep:2.2.0@sha256:25f086e7...` (`39` reglas EN VIVO), `https://qa-11x.tecnoconsultores.net/` (`v1.4.1` sincronizado con `QA-11X v3.23` / `3.23.1` EN VIVO) |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Cross-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 4** | Ola 4 (`v1.1.0`) — Primer Benchmark Público, Baseline Brownfield SARIF, Mutación Incremental por Graphify AST y OSCAL Multi-Framework | P1 · Depende de Suite `v1.0.0` (entregada); `Pasos 14–16` certificados localmente, `Paso 13` esperando runner en vivo | 🚧 En Progreso | 75% |
| **Hito 5.5** | Ola 5.5 (`v1.2.1` + `ops-11x v1.0.1`) — Interoperabilidad de 11 Repos, Hardening de Seguridad, Thin-Repo Puro y Estabilización L08 Mutación | P0 · Depende de Ola 5 `v1.2.0` y `ops-11x v1.0.0` (entregadas); `SPEC-ECOSYSTEM-WAVE55-V121` `APPROVED` (`23/23` bloques consensuados) | ⏳ Pendiente | 0% |

---

## 🚧 Hito 4: Ola 4 (`v1.1.0`) — Benchmarks Públicos, DX Brownfield y OSCAL Multi-Framework

**Prioridad:** P1 | **Pasos:** `13–16` (`3/4` pasos offline certificados localmente; `Paso 13` esperando confirmación de runner/modelo en vivo) | **Depende De:** Suite `v1.0.0` (`Olas 1–3`, entregada).  
**Criterios de Salida Verificables:** `qa-11x-website` `/benchmarks/` y `/es/benchmarks/` publican el primer estudio estadísticamente válido `N=12, runs=5` verificado offline vía `index_sha256`; `.agents/sarif-baseline.json` exige TTL (`<= 90d`), ratchet automático y bloqueo fail-closed de `CRITICAL`/secretos; la mutación incremental por Graphify AST corre en los stacks con mutadores con escalado fail-closed a `--full`; `qa-11x-compliance-bundle` soporta `--frameworks iso27001,soc2,eu-cra,dora|all` preservando determinismo bit-a-bit `v1.0.0` por defecto (`stig,asvs`); `20/20` tools MCP canónicos y `_budgets.py` permanecen intactos.

- [ ] **Paso 13 (`4.1`) — Primer Estudio Agéntico Público de Benchmarks (`qa-11x-lab` → `qa-11x-bench` → `qa-11x-website`):** Ejecutar corrida A/B opt-in publicable (`--suite extended`, `N=12` tareas, `runs=5`, orden balanceado `AB`/`BA`) con `1` harness/modelo frontier principal, ingestar criptográficamente vía `./scripts/bench.sh ingest` y sincronizar offline (`index_sha256`, `0` `fetch()` en runtime) en `/benchmarks/` y `/es/benchmarks/` reemplazando el snapshot Virgen `runs: []` sin advertencias de muestra baja.
- [x] **Paso 14 (`4.2`) — Baseline Brownfield SARIF Día-1 (`qa-testing-blueprints` M45 `7648527` + `qa-11x-lab` `0c0e6e7` + `qa-11x-website` `7a823fe`):** Aprobada `m45-sarif-brownfield-baseline.spec.md`; publicados `.agents/schemas/sarif-baseline.schema.json` (`"1.0"`) y evaluadores Dual-Consumer Python/TS (`.agents/scripts/sarif_baseline.py` `100755`, `mcp-server/src/security/sarifBaseline.ts`, propagación `partialFingerprints` en `sarifIngester.ts`, `audit-cli.ts`, `certify-gate.ts`, `certify_task_completion.sh`) con TTL `<= 90d`, ratchet automático `--prune` y prohibición fail-closed de `CRITICAL`/`SEC-03`/`SEC-04`/`SEC-06`/`SEC-10`; certificado offline (`1060` Vitest, `475` Pytest, `150` BATS, `73` Karate, `certify 10/10` `100%` diff-cov, `qa-11x-lab` `cli:m45-sarif-brownfield-baseline` y `E2E-01`/`E2E-02` PASS) con `20/20` tools MCP intactas.
- [x] **Paso 15 (`4.3`) — Mutación Incremental Guiada por Graphify AST (`qa-testing-blueprints` M46 `94c1407` + `qa-11x-ui` `9872e46` + `qa-11x-lab` `c6635da` + `qa-11x-website` `92e7c0e`):** Aprobada `m46-ast-incremental-mutation.spec.md`; ampliado `select_tests_by_blast_radius.py --emit-mutation-targets --write-summary` (diff + llamadores a 1 salto, `MSI >= 80%`, auto-escalado fail-closed a `--full` ante `callers >= 5`, seguridad/auth/RLS, `graph.json` ausente/corrupto, `main`/`release/*` o `--full`), cableados `9` `Makefile.example` por stack (`QA_MUTATION_MODE=incremental|full`), publicado el esquema dedicado `.agents/schemas/mutation-summary.v1.schema.json` (`"1.0"`, emitido en `.agents/.cache/mutation_summary.json` fuera de `.agents/artifacts/` + excluido en `forensicsReader.ts` de `qa-11x-ui` según `I8`) y preservada la raíz `v1` de `pr_verdict_attestation.json` `100%` inmutable (`I1`, `HTTP 422 = 0` contra `qa-11x-hub` `v1.0.0`); certificado offline (`475` Pytest `99.27%`, `100%` diff-cov, `73/73` Karate, `qa-11x-lab` `cli:m46-ast-incremental-mutation` y `E2E-01`/`E2E-02` `16s` PASS) con `_budgets.py` intacto.
- [x] **Paso 16 (`4.4`) — Mapeos de Controles OSCAL Multi-Framework (`qa-11x-compliance-bundle` `v1.1.0` `c002514` + `qa-11x-website` `7a823fe`):** Aprobada `v110-multi-framework-oscal.spec.md`; ampliado `control_catalog.py` en Python 3.15 stdlib puro (`0` deps) con flag opt-in `--frameworks` (default `stig,asvs` bit-a-bit idéntico a `v1.0.0`; opt-in `iso27001`, `soc2`, `eu-cra`, `dora`, `all`) en `props` OSCAL `1.1.3`, `traceability-matrix.{json,csv}`, reportes bilingües y enlace OpenVEX `v0.2.0` -> `EU-CRA`/`ISO 27001 A.8.8`; certificado offline (`59/59` Pytest `98.34%`, `7/7` BATS `100%` kcov, `mutmut` `87.44%` MSI, `qa-lab` `0.11s`, `E2E-01` Etapa 4 bit-idéntico PASS) y reflejado EN/ES en `qa-11x-website`.

---

## ⏳ Hito 5.5: Ola 5.5 (`v1.2.1` + `ops-11x v1.0.1`) — Interoperabilidad de 11 Repos, Hardening de Seguridad, Thin-Repo Puro y Estabilización L08 Mutación

**Prioridad:** P0 | **Pasos:** `21–24` (`0/4` `🟢 Listo`) | **Depende De:** Ola 5 `v1.2.0` + `ops-11x v1.0.0` (entregadas) | **Spec:** [`SPEC-ECOSYSTEM-WAVE55-V121`](docs/specs/ecosystem/wave55-ecosystem-hardening.spec.md) (`APPROVED`).  
**Criterios de Salida Verificables:** Los `23/23` bloques consensuados (`C-01..C-03`, `H-01..H-09`, `M-01..M-09`, `L-01..L-02`) certificados en Docker Rule Zero serializado con `0` rebuilds de imágenes `sinfallas/*`; `ops-11x` supera la Etapa 9 en `qa-11x-lab` `E2E-01`/`E2E-02` con digests OCI reales (`--group ops-11x`); `qa-11x-hub` aplica Cosign fail-closed directo (cero columnas extra) tras despliegue Producer-First y retira `LegacyFleetLockSchema`; `10/10` repos consumidores en Thin-Repo puro (`0` `.agents/scripts/` vendoreados); L08 Mutación (`>= 80%` MSI) verde en `mcp-server`/`hub`/`ui`/`bench` antes de modularizar monolitos; `9/9` grafos Graphify AST regenerados; `20/20` tools MCP, `_budgets.py`, `qa-11x-website` `ADR-001` (`62` rutas / `7` enlaces header), política manual de Launchpad y `QA-GIT-GATE-01` intactos.

- [ ] **Paso 21 (`5.5.1`) — Lote 1 `CRITICAL` Seguridad y Contratos Cross-Repo (`C-03` → `C-01` → `C-02` Producer-First):** Preservar severidad `CRITICAL` de OpenGrep, bloquear congelado en baseline de secretos (`gitleaks`/`trufflehog`/`OPS-SEC-001`) y precedencia `R6` en Core/UI/Lab (`C-03`); endurecer `ops-11x` `deploy_gate.py`/`ops-11x-qa-gate.yml` (`"APTO PARA MERGE"`, `attestation_sha256`, `worktree_clean`, `.hmac`/`.cosign.bundle`, `fleet.lock` `certified=true`), registrar `ops-11x` en `CONTRACTS.{md,es.md}`, cablear Etapa 9 en `qa-11x-lab` y `"group": "ops-11x"` en `fleet-sync` (`C-01`); desplegar Cosign Producer-First (`cosign_sidecar.py --yes`, `ci-adapters 3.23.1`, `live_hub_verify.py --cosign-bundle`) antes de activar Cosign fail-closed directo + verificación `.hmac` en `fleet.lock` + hash DSSE por curva + retiro de `LegacyFleetLockSchema` en `qa-11x-hub` y verificación real SHA-256 en `qa-11x-ui` (`C-02`).
- [ ] **Paso 22 (`5.5.2`) — Lote 2a Thin-Repo Puro, Paridad Dual-Consumer y Lab Wave 4–5 Real (`H-01` → `H-02` → `H-03`):** Corregir en Core `governanceDetector.ts`/`standardReadiness.ts`/`inspect-project.ts`/`inventory.ts`, podar `.agents/scripts/` + `.agents/backups/` + `instalar-hooks.sh` roto de `qa-11x-website` y `ops-11x`, y recablear sus `Makefile`/CI/`deploy.sh` a `@sinfallas/mcp-qa-11x` CLI en Docker efímero (`H-01`); exigir paridad fail-closed Python↔TS en `boundaries.json` (`source`/`forbidden`, guardia `0`-nodos, `root`/`shared`), corregir `ops-11x/.agents/boundaries.json`, activar autodetección ORM `src`-layout, exención `DOCS_ONLY` de CALM y passwords parametrizados en `java/docker-compose.qa.yml` (`H-02`); sincronizar Hub `1.2.0`/Core `3.23.1`/`base-python-poetry:3.15`, ampliar `fleetLockCheck.ts` a subcarpetas/imágenes oficiales/sin tag y sustituir stubs mockeados de Wave 4–5 en `qa-11x-lab` por `select_tests_by_blast_radius.py`, `squawk`, `opengrep`, `sarif-baseline`, `--frameworks all`, `trends` de Hub y `Cosign` reales (`H-03`).
- [ ] **Paso 23 (`5.5.3`) — Lote 2b Hardening Prod, Digests Reales `ops-11x`, Payloads Launchpad, Anti-SSRF y Guardia MCP (`H-04`..`H-09`):** Endurecer prod de `qa-11x-hub` (KeyDB ACL + `internal: true`, frontend `read_only` + `USER 101`, `uvicorn --proxy-headers` + test `429` vía Nginx, `+6` Karate v1.2.0, PG17 RLS, Playwright `TrendsPanel` SVG + `360px`) y `ops-11x` (KeyDB ACL + resolver `7` digests OCI reales vía `--group ops-11x`) (`H-04`); migrar `fleet-sync` y `compliance-bundle` de `make build-deb`/`control.in` a `packaging/deb-payloads/*/MANIFEST.json` de Launchpad + limpiar `4` residuos en `ops-11x` (`H-05`); alinear SARIF `SEC-06`/`SEC-PATH-01`/`I4`/64-hex en `ci-adapters`, `ops-11x` y `ui` (`H-06`); implementar Pre-DNS `_PinnedHTTPSConnection` + revalidación de redirects + `MAX_BYTES` en `fleet-sync/oci_transport.py` (`H-07`); endurecer `@sinfallas/mcp-ops-11x` (`OPS11X_WORKSPACE_ROOTS`, scaffold local controlado en `bootstrap_or_merge_ops` con `annotations` + `confirm_local_write`, `pnpm-lock.yaml` congelado) (`H-08`); fijar `verificar-secretos.sh` al `@sha256:` vigente de `base-bash-qa` + `--cap-drop=ALL`, completar matriz Trivy y pinear `qa-11x-website/docker-compose.qa.yml` (`H-09`).
- [ ] **Paso 24 (`5.5.4`) — Lote 3 Higiene Estructural, L08 Mutación Previa a Monolitos, Refresco AST y Espejo del Portal (`M-01`..`M-09`, `L-01`..`L-02`):** Aplicar default-deny RFC1918 + `OPS11X_DRIFT_ALLOW_CIDRS` (`M-01`), aislar `pumba` en `docker-compose.chaos.yml.example` (`M-02`), endurecer SSH `ops-11x-deploy-gate` (`M-03`), mover HTML de Stryker a `StrykerOutput/mutation.html` + orden code-point (`M-04`), propagar métricas Wave 4–5 + `4` relaciones CALM en `compliance-bundle` y retirar `"skipped"` de `ci-adapters`/`ui` (`M-06`), activar L08 Mutación (`>= 80%` MSI) en `mcp-server`/`hub`/`ui`/`bench` ANTES de modularizar monolitos `VIBE-ARCH-004` + purgar `fleet-sync/graphify-out/graphify-out/` + regenerar `9/9` grafos AST (`M-05`), sincronizar versiones/conteos/CALM/`lefthook.yml` de Hub/`README.{md,es.md}` Docker/tarjeta discreta `ops-11x` EN/ES en `qa-11x-website` (`ADR-001` intacto), añadir BATS `preview-ui.sh` + flags `--json` + regex dinámico E2E + test `/404` + trazabilidad `REQ-NNN` (`M-07`..`M-09`, `L-01`..`L-02`) y certificar el `E2E-01`/`E2E-02` completo de `9` etapas en `qa-11x-lab` antes de graduar la Ola 5.5.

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
  - Todos los canales principales de la suite están **EN VIVO** (`@sinfallas/mcp-qa-11x@3.23.1` y `@sinfallas/qa-11x-ui@1.1.0` en npmjs + Registro Oficial MCP, `sinfallas/qa-11x-hub-{api,web}:1.2.0` multi-arch en Docker Hub, `qa-11x-website` `v1.4.1` en Cloudflare Pages y `10/10` tags SemVer en GitHub).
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
