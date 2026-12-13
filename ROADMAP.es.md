<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva Maestra del Ecosistema (`ROADMAP.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global de coordinación de 12 pasos para los `10` repositorios de la suite QA-11X  
**Ola Activa:** `Ola 1` (`Hito 1`, `0/12` pasos completados)  
**Siguiente Paso en Cola:** **Paso 1** — `qa-testing-blueprints` (`Hito 43`)  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial de Suite:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Cross-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo registra **únicamente olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`) del ecosistema**. Los checklists granulares de implementación permanecen dentro del `ROADMAP.{md,es.md}` propio de cada repositorio.
> 2. Al alcanzar `100%` en una ola, resume el lanzamiento de suite en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y gradúala fuera de `ROADMAP.{md,es.md}`.
> 3. **Línea Base Entregada (`v0.1.0` satélites + `qa-11x v3.20.1`):** Preservada permanentemente en [CHANGELOG.es.md](CHANGELOG.es.md) y en el `CHANGELOG.es.md` de cada repositorio hermano.

---

## 🧭 Estado Actual

| Dimensión | Estado Vigente |
| :--- | :--- |
| **Ola Activa** | `Ola 1` (`Hito 1`) — Contratos del núcleo, aislamiento de `lab`, fix de `fleet.lock.json`, higiene de `website` y línea base de gobernanza `enterprise` |
| **Avance Global** | `0 / 12` pasos completados (`Ola 1: 0/4` · `Ola 2: 0/5` · `Ola 3: 0/3`) |
| **Siguiente Paso Recomendado** | **Paso 1** (`qa-testing-blueprints` `Hito 43` — desbloquea `5` satélites simultáneamente) |
| **Paralelizable Ahora Mismo** | **Pasos 1, 2, 3 y 4** tienen cero dependencias mutuas (manteniendo Docker serializado `QA_MAX_CONCURRENT_CONTAINERS=1`) |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Cross-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 1** | Ola 1 — Contratos del Núcleo, Aislamiento de Lab, Fleet Lock, Higiene Website y Gobernanza Enterprise | P0 · Sin bloqueadores upstream (desbloquea Ola 2) | ⏳ Pendiente | 0% |
| **Hito 2** | Ola 2 — Paridad de Satélites (`R1–R6`), Labs Embebidos (`< 60s`), Flujos de Publicación y Empaquetado `.deb` | P0 · Depende de Hito 1 (compuerta de salida Ola 1) | ⏳ Pendiente | 0% |
| **Hito 3** | Ola 3 — Portal Unificado de Suite, E2E Encadenado 9 Repos (`E2E-01`/`E2E-02`) y Congelación `v1.0.0` | P1 · Depende de Hito 2 (compuerta de salida Ola 2) | ⏳ Pendiente | 0% |

---

## ⏳ Hito 1: Ola 1 — Contratos del Núcleo, Aislamiento de Lab, Fleet Lock, Higiene Website y Gobernanza Enterprise

**Prioridad:** P0 | **Pasos:** `1–4` | **Desbloquea:** Ola 2 (`Pasos 5–9`) y Ola 3 (`Pasos 10–12`).  
**Criterios de Salida Verificables:** Schemas `.agents/schemas/*.schema.json` del núcleo publicados (`20/20` tools y `_budgets.py` intactos); `qa-11x-fleet-sync` emite `fleet.lock.json` `"1.0"` certificado tras `rotate --apply` (`R2`) y soporta caché XDG / `--manifest` externo; `qa-11x-lab` corre con `0` `docker.sock`, pines `@sha256:` y emite `results.json` `"1.2.0"` 64-hex (`R4`); `qa-11x-website` supera `QA-GIT-MODE-01` y `QA-GIT-GATE-01`; los `4` repos de Ola 1 cuentan con specs EARS `APPROVED`, `tier: "enterprise"`, documentación bilingüe y enlaces `tecno-consultores/*`.

- [ ] **Paso 1 — `qa-testing-blueprints` (`Hito 43`):** Redactar spec EARS `APPROVED`; publicar `.agents/schemas/*.schema.json` (`qa-11x-config.v3`, `qa-evidence.v1`, `pr-verdict-attestation.v1` con `manifest_sha256: string | null`, `session-diagnosis.v1`, `sarif-profile.v1`), `schema_version: "1.0.0"` aditivo en `diagnose-session`, `partialFingerprints` SARIF y enlaces del ecosistema de 10 repos (`make sync-governance lint-docs test-mcp test-py certify`).
- [ ] **Paso 2 — `qa-11x-fleet-sync` (`Hito 1 / v0.2.0`):** Redactar spec EARS `APPROVED`; corregir `rotate --apply → export-lock` (`R2`), congelar `fleet.lock.json` `"1.0"`, endurecer redirects/SSRF en `oci_client.py`, refactorizar estado/caché a XDG + `--manifest` externo + `readlink -f` (listo para clone Git y `.deb`), subir a `tier: "enterprise"`, añadir nota destacada de uso independiente + bloque de 10 repos en `README.{md,es.md}`, y entregar `tests/lab/` (`make qa-lab < 60s`) + `mutmut >= 80%`.
- [ ] **Paso 3 — `qa-11x-lab` (`Hito 1 / v0.2.0`):** Redactar spec EARS `APPROVED`; eliminar montaje `/var/run/docker.sock` (orquestación secuencial en host), fijar digests `@sha256:`, emitir `results.json` `"1.2.0"` (`arm_fingerprints` 64-hex, `selftest_passed`, `runs_per_task`, `runner` `claude | codex | custom` — `R4`), subir `.qa-11x.json` a `tier: "enterprise"` (`"ROADMAP.md": "enabled"`), crear docs de gobernanza en español faltantes (`README/CHANGELOG/TESTING/SECURITY.es.md`) y sincronizar enlaces de 10 repos.
- [ ] **Paso 4 — `qa-11x-website` (`Hito 2`):** Redactar spec EARS `APPROVED`; restaurar `100755/+x` (`QA-GIT-MODE-01`) preservando `.agents/scripts/`, rotar digests `@sha256:`, sincronizar `upstream-snapshot.json` a `3.20.1`, añadir CI solo-verificación (`QA-GIT-GATE-01`), subir `.qa-11x.json` a `tier: "enterprise"`, crear docs bilingües faltantes (`README/CHANGELOG/TESTING.es.md`, `SECURITY.{md,es.md}`) y sincronizar enlaces de 10 repos.

---

## ⏳ Hito 2: Ola 2 — Paridad de Satélites (`R1–R6`), Labs Embebidos (`< 60s`), Flujos de Publicación y Empaquetado `.deb`

**Prioridad:** P0 | **Pasos:** `5–9` | **Depende De:** Hito 1 (compuerta de salida Ola 1). | **Desbloquea:** Ola 3 (`Pasos 10–12`).  
**Criterios de Salida Verificables:** Las `6` regresiones de `v0.1.0` (`R1–R6`) cerradas con pruebas permanentes; los `6` satélites pasan `make qa-lab` en `< 60s` offline (`--network none`, Huella Cero); los `10` repos en `tier: "enterprise"` con `0` enlaces obsoletos `sinfallas/qa-11x-*` y specs EARS `APPROVED`; flujos locales de publicación listos para `qa-11x-ui` (`npmjs` + MCP Registry), `qa-11x-hub` (Docker Hub multi-arch), `qa-11x-compliance-bundle` (`.deb`) y `qa-11x-fleet-sync` (`.deb` en `v0.3.0`); `qa-11x-bench` emite `dist/leaderboard.json` `"1.0.0"` verificado (`$0` offline).

- [ ] **Paso 5 — `qa-11x-ci-adapters` (`Hito 1–2 / v0.2.0–v0.3.0`, deps: Pasos 1, 2):** Redactar spec EARS `APPROVED`; resolver distribución del runner con `0` imágenes OCI nuevas, publicar SARIF de Azure en `CodeAnalysisLogs`, exigir `@sha256:` en runtime, emitir `ci_gate_result.json` `"1.0.0"` vía JSON Python, alinear perfil SARIF (`R6`), añadir reglas `zizmor`, subir a `tier: "enterprise"` (`SECURITY.es.md`, corregir `4` enlaces obsoletos, añadir guía de consumo por proveedor y mirror GitLab), y entregar `tests/lab/` (`make qa-lab < 60s`).
- [ ] **Paso 6 — `qa-11x-compliance-bundle` (`Hito 1–2 / v0.2.0–v0.3.0`, deps: Pasos 1, 2, 5):** Redactar spec EARS `APPROVED`; soportar `sbom.cyclonedx.json` (`R5`), OSCAL `1.1.3` `back-matter`, perfil SARIF (`R6`), `verify` `.tar.gz`/multi-JSONL, `ci_gate_result.json` + VEX + SLSA v1.1 VSA, subir a `tier: "enterprise"` (corregir `10` enlaces obsoletos, ajustar alcance en README, añadir nota destacada de uso independiente), añadir `readlink -f` + `make build-deb` local (`.deb` `Architecture: all` + `SHA256SUMS`), y entregar `tests/lab/` (`< 60s`, `0` código fuente).
- [ ] **Paso 7 — `qa-11x-hub` (`Hito 1–2 / v0.2.0–v0.3.0`, deps: Pasos 1, 2; + 5, 6 para `v0.3.0`):** Redactar spec EARS `APPROVED`; corregir `manifest_sha256: str | null` (`R1`), migrar `fleet_lock.py` a `fleet-sync` `"1.0"` (`R2`), corregir SARIF `rejected`/`float()` (`R6`), quitar tope de 100 repos en KPIs, Nginx `3m`, rate-limit KeyDB, deduplicación + ingesta `bundle-manifest.json`, corregir `2` enlaces obsoletos + `"ROADMAP.md": "enabled"`, añadir flujo local multi-arch a Docker Hub (`sinfallas/qa-11x-hub-{api,web}`, `docker-compose.prod.yml` pineado `@sha256:`), y entregar `tests/lab/` (`< 60s`) + `make qa-lab-live`.
- [ ] **Paso 8 — `qa-11x-ui` (`Hito 1–2 / v0.2.0–v0.3.0`, deps: Paso 1; + 5 para `v0.3.0`):** Redactar spec EARS `APPROVED`; corregir `forensicsReader.ts` `{report}` + `.agents/.cache/forensics/` (`R3`), `_meta.ui.csp` estricto, verificación `attestation_sha256`, `app_list_workspaces`, perfil SARIF (`R6`), SVG paginado N-hop + `boundaries.json` (`< 2 MiB`), subir a `tier: "enterprise"` (corregir `6` enlaces obsoletos + URL en `plugin.json`), preparar publicación local `npmjs` (`@sinfallas/qa-11x-ui`) + MCP Registry (`server.json`, `scripts/publicar-mcp.sh`), y entregar `tests/lab/` (`< 60s` MCP stdio `:ro`) + `make qa-lab-e2e`.
- [ ] **Paso 9 — `qa-11x-bench` (`Hito 1–2 / v0.2.0–v0.3.0`, deps: Paso 3):** Redactar spec EARS `APPROVED`; ingerir `results.json` `"1.2.0"` 64-hex de `qa-11x-lab` + `claude | codex | custom` (`R4`), `pass^k` insesgado `C(c,k)/C(n,k)`, IC bootstrap para `mutation_killed`/`duration_ms`, reemplazar `ipc: host` por `shm_size: "1gb"`, subir a `tier: "enterprise"` (corregir `2` enlaces obsoletos), y entregar `tests/lab/` (`< 60s`, `$0` offline) + `make qa-lab-e2e` emitiendo `dist/leaderboard.json` `"1.0.0"` verificado.

---

## ⏳ Hito 3: Ola 3 — Portal Unificado de Suite, E2E Encadenado 9 Repos (`E2E-01`/`E2E-02`) y Congelación `v1.0.0`

**Prioridad:** P1 | **Pasos:** `10–12` | **Depende De:** Hito 2 (compuerta de salida Ola 2).  
**Criterios de Salida Verificables:** `qa-11x-website` opera como portal oficial unificado de usuario final para toda la suite QA-11X (`/`, guía de instalación por perfil, `/ecosystem/`, `/benchmarks/` offline validando `index_sha256`); `qa-11x-lab` supera `E2E-01` (`< 90s`) y `E2E-02` con Huella Cero en los `9` repos funcionales (`:ro`); `qa-testing-blueprints` (`Hito 44`) y los `6` satélites congelan contratos `v1.0.0` con `certify_11x_gate` limpio (`QA-TEST-SYNC-01`).

- [ ] **Paso 10 — `qa-11x-website` (`Hito 3`, deps: Pasos 4, 9):** Realizar primero un **Análisis de Arquitectura de Información y Reestructuración UX Anti-Saturación** (aplicando `refactoring-ui` / divulgación progresiva para integrar `10` repos, documentación por proyecto, guías de instalación por perfil y benchmarks sin saturar visualmente el sitio), redactar spec EARS `APPROVED`, ascender `qa-11x-website` a **Portal Oficial Unificado de Usuario Final de toda la Suite QA-11X** (con publicación obligatoria EN + ES de la documentación de cada proyecto) y entregar rutas SSG bilingües `/ecosystem/` (`10` repos) y `/benchmarks/` (`sync-leaderboard.mjs` offline validando `dist/leaderboard.json` `"1.0.0"` + `index_sha256`, `0` fetch runtime, `0 v-html`, `0 <form>`).
- [ ] **Paso 11 — `qa-11x-lab` (`Hito 2–3 / v0.3.0–v1.0.0`, deps: Pasos 3, 5–10):** Redactar spec EARS `APPROVED`; incorporar escenario inmutable `scenarios/23-ecosystem-e2e-golden` (`:ro`, sin mutar `07-*`) y `./harness/run-lab.sh ecosystem` ejecutando `E2E-01` (`golden-chain-offline`, `< 90s`, `0` `docker.sock`) + `E2E-02` (`adversarial-chain-fail-closed`, protegiendo `R1–R6` + Huella Cero en todos los repos) + `--with-live-hub` opt-in.
- [ ] **Paso 12 — `qa-testing-blueprints` (`Hito 44`) + `6` Satélites (`v1.0.0`, deps: Pasos 1, 2, 11):** Redactar spec EARS `APPROVED`; añadir `qa-11x doctor --fleet-lock <path>` opt-in (`0` tools MCP nuevas), registrar `sinfallas/qa-11x-hub-{api,web}` en `qa-11x-fleet-sync`, congelar contratos `v1.0.0` en los `6` satélites y certificar localmente toda la suite de `10` repositorios bajo `QA-GIT-GATE-01`.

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

## 📌 Prerrequisitos Manuales del Operador y Mejoras Opcionales Pospuestas

- **Repositorios en Docker Hub (Antes del Paso 7):** El operador crea manualmente `sinfallas/qa-11x-hub-api` y `sinfallas/qa-11x-hub-web` en Docker Hub antes de ejecutar `make publish-docker` localmente en `qa-11x-hub` (`QA-GIT-GATE-01`).
- **Espejo en GitLab para CI Components (Antes/Con el Paso 5):** Dado que GitLab no permite `include: component:` directo desde GitHub, mantener un espejo de solo lectura de `tecno-consultores/qa-11x-ci-adapters` en GitLab (p. ej. `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) para el catálogo público de GitLab CI/CD.
- **Workspace Multi-Root en el IDE:** Añadir `/home/sinfallas/Dropbox/git/tecno-consultores/qa-11x-ecosystem` como carpeta del workspace en el IDE para que toda nueva sesión IA cargue `AGENTS.md` automáticamente.
- **Mejoras Opcionales Pospuestas (Post-Ola 2/3, Opt-In):**
  - Perfil de organización `tecno-consultores/.github` (`profile/README.md`) apuntando a `qa-11x-website` y `qa-11x-ecosystem`.
  - Paquete `.deb` opcional solo para el cliente `qa-11x-hub-ingest` (`Architecture: all`) envolviendo `scripts/hub-ingest.sh` + `hub_ingest_client.py` (mientras el servidor Hub se distribuye por Docker Hub).
  - Repositorio APT firmado con GPG (`apt.tecnoconsultores.net`) una vez que los paquetes `.deb` de `qa-11x-compliance-bundle` y `qa-11x-fleet-sync` operen localmente con `SHA256SUMS`.
  - Script opcional de solo lectura `scripts/ecosystem-status.py` (Docker offline) que lea los `9` `ROADMAP.md` hermanos para reportar avance por ola y detectar deriva frente a `qa-11x-ecosystem/ROADMAP.md`.

---

## 🚫 Fuera de Alcance / Decisiones de No-Hacer

- **Sin Código de Producto ni Checklists Duplicados en `qa-11x-ecosystem`:** Las tareas granulares viven en el `ROADMAP.{md,es.md}` propio de cada repositorio; los tutoriales y guías de instalación de usuario final viven en `qa-11x-website`.
- **Sin Instalador Remoto Global `curl | bash`:** Contradice la seguridad de cadena de suministro de QA-11X; la distribución usa canales nativos verificados (`npmjs` + MCP Registry, Docker Hub multi-arch, plantillas Git SHA-40 y paquetes `.deb` `Architecture: all` + `SHA256SUMS`).
- **Sin CI de Despliegue/Publicación Automática (`QA-GIT-GATE-01`), Sin Nueva Imagen OCI para `ci-adapters`, Sin Empaquetado PyPI para `fleet-sync`/`compliance-bundle`, Sin `.deb` para `qa-11x-bench` y Sin Nuevas Tools MCP Más Allá de `20`.**
