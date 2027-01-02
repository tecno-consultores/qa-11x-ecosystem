<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva Maestra del Ecosistema (`ROADMAP.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global de coordinación de 24 pasos para los `10` repositorios de la suite QA-11X + interoperabilidad hermana con `ops-11x` (`Olas 1–3` / `12` pasos entregados en `v1.0.0`; `Ola 4` / `3/3` pasos offline certificados en `v1.1.0` con el Paso `13` cerrado formalmente como diferido por falta de runners/cuota externos; `Ola 5` / `4/4` pasos graduados en `v1.2.0`; `Ola 5.5` / `4/4` pasos de estabilización graduados en `v1.2.1` + `ops-11x v1.0.1`; `v1.2.2–v1.4.3` Remediación de Auditoría, `QA-LAB-11X-STD`, Stack IaC #16, Políglota/Kotlin, Skills #14–#15, Capa 14/MG-05–06, Branch Handoff, Remote SSH Workspace Runner y `base-ops-11x:2.1.1` Multi-Arch)  
**Ola Activa:** `Ninguna` *(Modo mantenimiento — todas las olas offline planificadas graduadas en [CHANGELOG.es.md](CHANGELOG.es.md); listo para la siguiente ola)*  
**Siguiente Paso en Cola:** `Ninguno` *(Paso 13 (`4.1`) cerrado/diferido formalmente — no se dispone de runners multi-agente/cuota en vivo; toda la infraestructura offline de benchmarks queda 100% lista)*  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial de Suite:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Cross-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo registra **únicamente olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`) del ecosistema**. Los checklists granulares de implementación permanecen dentro del `ROADMAP.{md,es.md}` propio de cada repositorio.
> 2. Al alcanzar `100%` en una ola, resume el lanzamiento de suite en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y gradúala fuera de `ROADMAP.{md,es.md}`.
> 3. **Historial Entregado (línea base `v0.1.0` + `Olas 1–3` Pasos 1–12 / Suite `v1.0.0` + `Ola 4` Pasos Offline 14–16 / `v1.1.0` + `Ola 5` Pasos 17–20 / Suite `v1.2.0` + `Ola 5.5` Pasos 21–24 / Suite `v1.2.1` + `ops-11x v1.0.1` + `v1.2.2–v1.4.3` Hardening de Auditoría, `QA-LAB-11X-STD`, IaC/Políglota `v3.26`, Skills #14–#15 `v3.28`, L14/Anti-Trampas `v3.29`/`lab 1.6.0`, Branch Handoff `v3.31` y Remote SSH Runner `v3.32.1`):** Preservado permanentemente en [CHANGELOG.es.md](CHANGELOG.es.md) y en el `CHANGELOG.es.md` de cada repositorio hermano.

---

## 🧭 Estado Actual

| Dimensión | Estado Vigente |
| :--- | :--- |
| **Ola Activa** | **Ninguna (`0` olas abiertas).** Los `23/23` pasos de ingeniería offline (`Olas 1–3`, `Ola 4` Pasos offline `14–16`, `Ola 5`, `Ola 5.5` + `ops-11x v1.0.1` y `v1.2.2–v1.4.3`) están **`100%` Certificados y Graduados** en [CHANGELOG.es.md](CHANGELOG.es.md). |
| **Avance Global** | `23 / 23` pasos ejecutables offline completados (`Olas 1–3 v1.0.0: 12/12 ✅` · `Ola 4 v1.1.0: 3/3 offline ✅ + Paso 13 cerrado/diferido` · `Ola 5 v1.2.0: 4/4 ✅` · `Ola 5.5 v1.2.1 + ops-11x v1.0.1: 4/4 ✅` · `11/11` contratos v1.0.0 + `5/5` Olas 4–5 + puente `ops-11x` Congelados · `10/10` repos consumidores en Thin-Repo puro + `tier: "enterprise"` + `llms.txt <= 4 KB`) |
| **Ítem Externo Cerrado / Diferido** | **Paso 13 (`4.1`) — Primer Estudio Agéntico Público de Benchmarks (`N=12, runs=5`):** Cerrado formalmente como **No Ejecutado (Requerimientos Externos No Disponibles)** por no contar en este entorno con otros agentes/runners externos ni cuota de cómputo en vivo (`120` ejecuciones). Toda la infraestructura offline (`qa-11x-lab`, `qa-11x-bench` y el snapshot Virgen `runs: []` en `/benchmarks/`) permanece `100%` implementada, verificada y lista para ejecución futura opt-in. |
| **Artefactos Publicados y Tags Git** | **Registros en Vivo:** `@sinfallas/mcp-qa-11x@3.32.1` y `@sinfallas/qa-11x-ui@1.3.0` (npmjs + Registro Oficial MCP EN VIVO), `sinfallas/qa-11x-hub-api:1.2.2@sha256:9d521aa1...` y `sinfallas/qa-11x-hub-web:1.2.2@sha256:6cd349fa...` (Docker Hub multi-arch `amd64`/`arm64` EN VIVO, sin cambios en `v1.2.3`), `sinfallas/base-ops-11x:2.1.1@sha256:8b5751ca...` (multi-arch `amd64`/`arm64`, sin Ansible EN VIVO), `sinfallas/base-python-uv:3.15@sha256:b7b2fe03...` (`squawk`+`cosign`+`zizmor` EN VIVO), `sinfallas/base-sast-opengrep:2.2.0@sha256:759284e4...` (`42` reglas incl. HCL EN VIVO), `sinfallas/base-opentofu:1.13@sha256:83c90756...` y `sinfallas/base-terraform:1.17@sha256:7fb28d03...` (IaC multi-arch EN VIVO), `sinfallas/base-c-cpp:{15,14,13}` (`:15@sha256:d00a0a1d...`, C/C++/Asm multi-arch `MIT` EN VIVO) y `sinfallas/base-linux-kernel:{15,14,13}` (`:15@sha256:a3336a0c...`, búsqueda de errores en Kernel Linux multi-arch `MIT` EN VIVO), PPA Ubuntu en Launchpad [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff) (`qa-11x-compliance-bundle` `1.2.3-1`, `qa-11x-fleet-sync` `1.3.1-1`, `qa-11x-hub-ingest` `1.2.3-1`, `ops-11x-target-host`, `ops-11x-runner-host`), `https://qa-11x.tecnoconsultores.net/`, `https://docs-11x.tecnoconsultores.net/`. **Últimos Tags Git (`origin`):** `qa-11x` `3.32.1`, `qa-11x-ui` `v1.3.0`, `qa-11x-hub` `v1.2.3`, `qa-11x-compliance-bundle` `v1.2.3`, `qa-11x-fleet-sync` `v1.3.1`, `qa-11x-ci-adapters` `v1.2.0`, `qa-11x-bench` `v1.1.0`, `qa-11x-lab` `1.6.1`, `qa-11x-ecosystem` `v1.4.3`. |

---

## 📊 Olas Activas y Planificadas del Ecosistema

_No hay olas activas en curso. Todas las Olas `1–5.5` (incluidos los Pasos offline `14–16` de la Ola 4, con el Paso `13` cerrado/diferido formalmente por falta de runners/cuota externos) han sido graduadas a [CHANGELOG.es.md](CHANGELOG.es.md). Las nuevas olas cross-repo se registrarán aquí justo a tiempo con una spec EARS `APPROVED` en `docs/specs/ecosystem/`._

---

## 🧪 Gobernanza de Laboratorios y E2E

- **Labs Embebidos en Satélites (`6/6`, Cero Repos `-lab` Separados):** Cada satélite implementa `tests/lab/{fixtures/{virgin,nominal,degraded},mutants,verify_lab.*}` ejecutable vía `make qa-lab` en `< 60s` offline (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`, Huella Cero). Las suites de navegador/Compose se mantienen separadas en `make qa-lab-e2e` (`ui`, `bench`) y `make qa-lab-live` (`hub` `internal: true`).
- **E2E Encadenado del Ecosistema (`qa-11x-lab`):** `scenarios/23-ecosystem-e2e-golden` (`:ro`) alimenta `E2E-01` (`golden-chain-offline`, 9 pasos secuenciales orquestados desde host incl. Etapa 9 `ops-11x`, `< 90s`) y `E2E-02` (`adversarial-chain-fail-closed`, verificando fallo cerrado en `R1–R6` + `ops-11x` + Huella Cero).
- **Verificación del Plano de Control (`qa-11x-ecosystem`):** Validado offline dentro de `sinfallas/base-python-uv:3.15@sha256:...` (`--network none`, `:ro`) con `verify_roadmap_consistency.py --require-living-roadmap` y comprobación de paridad bilingüe EN↔ES en los `10` repositorios.

---

## 🔗 Contratos de Integración y No-Regresión

- La matriz completa de contratos compartidos (`11` contratos, dueños, consumidores, versiones, estado de congelación y regresiones `R1–R6`) se mantiene en [CONTRACTS.es.md](CONTRACTS.es.md).
- **Política de Evolución:** Solo campos opcionales aditivos dentro de `v0.x`/`v1.x`; cero cambios de tipo escalar (`int` vs `str`) en campos `schema_version` existentes; los productores superan su compuerta de salida antes de que los consumidores adopten nuevos contratos.
- **Regla de Publicación de Documentación en el Sitio Web (EN + ES):** Cada vez que se cree o actualice documentación de usuario o arquitectura de cualquier repositorio de la suite QA-11X, debe publicarse también en `qa-11x-website` respetando el inglés (`/` canónico) y el español (`/es/` espejo), bajo la Arquitectura de Información anti-saturación definida antes del Paso 10.

---

## 📌 Acciones Manuales de Liberación del Operador y Mejoras Opcionales Pospuestas

- **Distribución Online Iniciada por el Operador (`QA-GIT-GATE-01`, Solo Manual):**
  - Todos los canales principales de la suite están **EN VIVO** (`@sinfallas/mcp-qa-11x@3.32.1` y `@sinfallas/qa-11x-ui@1.3.0` en npmjs + Registro Oficial MCP, `sinfallas/qa-11x-hub-{api,web}:1.2.2` multi-arch en Docker Hub, paquetes `.deb` firmados para Ubuntu `24.04`/`26.04` en [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff), `qa-11x-website` + `docs-11x` en Cloudflare Pages y `10/10` tags SemVer en GitHub).
  - **Empaquetado Debian/Ubuntu Manual (PPA en `Launchpad.net` `ppa:sinfallas/stuff` EN VIVO):** El operador construye y publica manualmente todos los paquetes `.deb` en [`ppa:sinfallas/stuff`](https://launchpad.net/~sinfallas/+archive/ubuntu/stuff) (`qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, `ops-11x-target-host`, `ops-11x-runner-host` en vivo para `noble` y `resolute`, además del payload verificado solo-cliente `qa-11x-hub-ingest` listo en `qa-11x-hub/packaging/deb-payloads/qa-11x-hub-ingest/MANIFEST.json`; `0` GitHub Actions para `.deb`, `0` `.deb` construidos por agentes IA, `0` repositorio APT propio — `apt.tecnoconsultores.net` descartado definitivamente). Los repositorios destinados a Debian entregan únicamente **payloads limpios verificados** (pasando `ShellCheck`/`BATS`/`Pytest`) y un **manifiesto claro de empaquetado** (`MANIFEST.json`).
  - `qa-11x-fleet-sync`: ejecutar rotación viva multi-repo (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) cuando se reconstruyan imágenes base.
- **Espejo en GitLab para CI Components:** Mantener un espejo de solo lectura de `tecno-consultores/qa-11x-ci-adapters` en GitLab (p. ej. `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) para el catálogo público de GitLab CI/CD.
- **Workspace Multi-Root en el IDE:** Añadir `<workspace-root>/qa-11x-ecosystem` como carpeta del workspace en el IDE para que toda nueva sesión IA cargue `AGENTS.md` automáticamente.
- **Mejoras Opcionales Pospuestas (Post-`v1.0.0`, Opt-In):**
  - Perfil de organización `tecno-consultores/.github` (`profile/README.md`) apuntando a `qa-11x-website` y `qa-11x-ecosystem`.
  - *(Entregados en `v1.3.0` (`CHANGELOG.es.md`): payload verificado `qa-11x-hub-ingest` `1.2.3-1` para Launchpad, `qa-11x-fleet-sync` `v1.2.0` Trivy offline / `audit-sources` / `--strict` / `--report-md` y `scripts/ecosystem-status.py` solo lectura en Docker offline.)*

---

## 🚫 Fuera de Alcance / Decisiones de No-Hacer

- **Sin Código de Producto ni Checklists Duplicados en `qa-11x-ecosystem`:** Las tareas granulares viven en el `ROADMAP.{md,es.md}` propio de cada repositorio; los tutoriales y guías de instalación de usuario final viven en `qa-11x-website`.
- **Sin Instalador Remoto Global `curl | bash`:** Contradice la seguridad de cadena de suministro de QA-11X; la distribución usa canales nativos verificados (`npmjs` + MCP Registry, Docker Hub multi-arch, plantillas Git SHA-40 y paquetes `.deb` empaquetados manualmente por el operador en **Launchpad.net PPA** a partir de payloads/manifiestos verificados).
- **Sin CI de Despliegue/Publicación Automática (`QA-GIT-GATE-01`), Sin GitHub Actions para `.deb`, Sin `.deb` Construidos por IA, Sin Repositorio APT Propio (`apt.tecnoconsultores.net`), Sin Nueva Imagen OCI para `ci-adapters`, Sin Empaquetado PyPI para `fleet-sync`/`compliance-bundle`, Sin `.deb` para `qa-11x-bench` y Sin Nuevas Tools MCP Más Allá de `20`.**
