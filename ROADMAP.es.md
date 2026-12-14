<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva Maestra del Ecosistema (`ROADMAP.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global de coordinación de 12 pasos para los `10` repositorios de la suite QA-11X  
**Ola Activa:** `Ola 3` (`Hito 3`, `9/12` pasos completados — `Ola 1` y `Ola 2` graduadas)  
**Siguiente Paso en Cola:** **Paso 10** (`qa-11x-website` `Hito 3`: reestructuración IA anti-saturación + portal unificado de suite)  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial de Suite:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Cross-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo registra **únicamente olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`) del ecosistema**. Los checklists granulares de implementación permanecen dentro del `ROADMAP.{md,es.md}` propio de cada repositorio.
> 2. Al alcanzar `100%` en una ola, resume el lanzamiento de suite en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y gradúala fuera de `ROADMAP.{md,es.md}`.
> 3. **Historial Entregado (línea base `v0.1.0` + `Ola 1` Pasos 1–4 + `Ola 2` Pasos 5–9):** Preservado permanentemente en [CHANGELOG.es.md](CHANGELOG.es.md) y en el `CHANGELOG.es.md` de cada repositorio hermano.

---

## 🧭 Estado Actual

| Dimensión | Estado Vigente |
| :--- | :--- |
| **Ola Activa** | `Ola 3` (`Hito 3`) — Portal Unificado de Suite (`qa-11x-website`), E2E encadenado 9 repos (`E2E-01`/`E2E-02` en `qa-11x-lab`) y congelación `v1.0.0` |
| **Avance Global** | `9 / 12` pasos completados (`Ola 1: 4/4 ✅` · `Ola 2: 5/5 ✅` · `Ola 3: 0/3`) |
| **Siguiente Paso Recomendado** | **Paso 10** (`qa-11x-website` `Hito 3` — Análisis IA y Reestructuración UX Anti-Saturación -> portal unificado, `/ecosystem/` y `/benchmarks/`) |
| **Paralelizable Ahora Mismo** | **Paso 10** va primero (el Paso 11 `E2E-01` Etapa 8 consume `qa-11x-website` `sync-leaderboard.mjs`, y el Paso 12 certifica `v1.0.0` tras el Paso 11) |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Cross-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| **Hito 3** | Ola 3 — Portal Unificado de Suite, E2E Encadenado 9 Repos (`E2E-01`/`E2E-02`) y Congelación `v1.0.0` | P1 · Compuertas de salida Ola 1 y Ola 2 superadas (`9/9` repos `tier: "enterprise"`, `6/6` labs embebidos, `R1–R6` cerradas) | ⏳ Pendiente | 0% |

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

- **Seguimientos Online Iniciados por el Operador de Ola 1 (`QA-GIT-GATE-01`):**
  - `qa-11x-fleet-sync` (`Hito 1`, `90%`): ejecutar la primera rotación viva multi-repo (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) en repositorios hermanos cuando corresponda.
  - `qa-11x-website` (`Hito 2`, `80%`): ejecutar el cutover local en Docker hacia Cloudflare Pages (`./scripts/deploy.sh`, dominio `qa-11x.tecnoconsultores.net`, redirect `301` `/qa-11x/*` y paridad `websiteUrl` tras HTTP `200`).
- **Repositorios en Docker Hub (Antes del Paso 7):** El operador crea manualmente `sinfallas/qa-11x-hub-api` y `sinfallas/qa-11x-hub-web` en Docker Hub antes de ejecutar `make publish-docker` localmente en `qa-11x-hub` (`QA-GIT-GATE-01`).
- **Espejo en GitLab para CI Components (Antes/Con el Paso 5):** Dado que GitLab no permite `include: component:` directo desde GitHub, mantener un espejo de solo lectura de `tecno-consultores/qa-11x-ci-adapters` en GitLab (p. ej. `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) para el catálogo público de GitLab CI/CD.
- **Workspace Multi-Root en el IDE:** Añadir `<workspace-root>/qa-11x-ecosystem` como carpeta del workspace en el IDE para que toda nueva sesión IA cargue `AGENTS.md` automáticamente.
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
