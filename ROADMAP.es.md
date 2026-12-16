<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗺️ Hoja de Ruta Viva Maestra del Ecosistema (`ROADMAP.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](ROADMAP.md) · **Español (Espejo 1:1)**

**Alcance:** Cola global de coordinación de 12 pasos para los `10` repositorios de la suite QA-11X  
**Ola Activa:** *Ninguna activa* — `Ola 1`, `Ola 2` y `Ola 3` (`12/12` pasos, `100%`) graduadas a `v1.0.0`  
**Siguiente Paso en Cola:** Distribución manual post-`v1.0.0` por el operador (`git tag` / `git push` / `npm publish` / despliegue Cloudflare Pages bajo `QA-GIT-GATE-01`) y mejoras opcionales de backlog  
**Registro de Contratos:** [CONTRACTS.es.md](CONTRACTS.es.md) · **Historial de Suite:** [CHANGELOG.es.md](CHANGELOG.es.md) · **Specs Cross-Repo:** [docs/specs/ecosystem/README.es.md](docs/specs/ecosystem/README.es.md)

> **POLÍTICA DE HOJA DE RUTA VIVA (Patrón A — Estándar QA-11X):**
> 1. Este archivo registra **únicamente olas activas (`🚧 En Progreso`) y planificadas (`⏳ Pendiente`) del ecosistema**. Los checklists granulares de implementación permanecen dentro del `ROADMAP.{md,es.md}` propio de cada repositorio.
> 2. Al alcanzar `100%` en una ola, resume el lanzamiento de suite en [CHANGELOG.es.md](CHANGELOG.es.md) (y `CHANGELOG.md`) y gradúala fuera de `ROADMAP.{md,es.md}`.
> 3. **Historial Entregado (línea base `v0.1.0` + `Ola 1` Pasos 1–4 + `Ola 2` Pasos 5–9 + `Ola 3` Pasos 10–12 / Congelación Suite `v1.0.0`):** Preservado permanentemente en [CHANGELOG.es.md](CHANGELOG.es.md) y en el `CHANGELOG.es.md` de cada repositorio hermano.

---

## 🧭 Estado Actual

| Dimensión | Estado Vigente |
| :--- | :--- |
| **Ola Activa** | *Ninguna activa* — Las `3` olas planificadas (`Ola 1`, `Ola 2`, `Ola 3`) fueron graduadas (`100%`) |
| **Avance Global** | `12 / 12` pasos completados (`Ola 1: 4/4 ✅` · `Ola 2: 5/5 ✅` · `Ola 3: 3/3 ✅` · `11/11` contratos Congelados `v1.0.0` · `10/10` repos `tier: "enterprise"`) |
| **Siguiente Paso Recomendado** | Aprobar con 2FA en npmjs.com los `2` paquetes en cola de *Staged Publishing* (`@sinfallas/mcp-qa-11x@3.22.0` y `@sinfallas/qa-11x-ui@1.0.0`) y ejecutar `--registry-only` para registrar ambos en el Registro Oficial MCP |
| **Artefactos Publicados en Vivo** | `https://qa-11x.tecnoconsultores.net/` (`v1.3.0`, `62` rutas EN/ES + `/ecosystem/` + `/benchmarks/` EN VIVO), `sinfallas/qa-11x-hub-{api,web}:1.0.0` (`linux/amd64,linux/arm64` EN VIVO en Docker Hub), `@sinfallas/mcp-qa-11x@3.22.0` y `@sinfallas/qa-11x-ui@1.0.0` (enviados a npmjs Staged Publishing) |

---

## 📊 Olas Activas y Planificadas del Ecosistema

| Hito | Nombre de la Ola | Prioridad y Dependencias Cross-Repo | Estado | Progreso |
| :--- | :--- | :--- | :---: | :---: |
| *Ninguno activo* | Los `12/12` pasos planificados de las `Olas 1–3` (Congelación de Contratos `v1.0.0` de la Suite) se graduaron a [CHANGELOG.es.md](CHANGELOG.es.md). Los `10/10` repositorios están certificados localmente bajo Rule Zero y `QA-GIT-GATE-01`. | Mantenimiento de Suite y Backlog Post-`v1.0.0` Opt-In | ✅ Al Día | 100% |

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
  - Aprobar con 2FA en npmjs.com las versiones en *Staged Publishing* (`@sinfallas/mcp-qa-11x@3.22.0` y `@sinfallas/qa-11x-ui@1.0.0`) y luego ejecutar `./scripts/publicar-mcp.sh --registry-only` en ambos repos para registrar sus `server.json` en el Registro Oficial MCP (`qa-11x-website` `v1.3.0` ya está en vivo en Cloudflare Pages y `sinfallas/qa-11x-hub-{api,web}:1.0.0` ya están en vivo multi-arch en Docker Hub).
  - `qa-11x-fleet-sync`: ejecutar rotación viva multi-repo (`./scripts/fleet-sync.sh verify-contracts --group qa-11x` → `rotate --apply`) cuando se reconstruyan imágenes base.
- **Espejo en GitLab para CI Components:** Mantener un espejo de solo lectura de `tecno-consultores/qa-11x-ci-adapters` en GitLab (p. ej. `gitlab.com/tecno-consultores/qa-11x-ci-adapters`) para el catálogo público de GitLab CI/CD.
- **Workspace Multi-Root en el IDE:** Añadir `<workspace-root>/qa-11x-ecosystem` como carpeta del workspace en el IDE para que toda nueva sesión IA cargue `AGENTS.md` automáticamente.
- **Mejoras Opcionales Pospuestas (Post-`v1.0.0`, Opt-In):**
  - Perfil de organización `tecno-consultores/.github` (`profile/README.md`) apuntando a `qa-11x-website` y `qa-11x-ecosystem`.
  - Paquete `.deb` opcional solo para el cliente `qa-11x-hub-ingest` (`Architecture: all`) envolviendo `scripts/hub-ingest.sh` + `hub_ingest_client.py` (mientras el servidor Hub se distribuye por Docker Hub).
  - Repositorio APT firmado con GPG (`apt.tecnoconsultores.net`) una vez publicados los paquetes `.deb` de `qa-11x-compliance-bundle` (`1.0.0`) y `qa-11x-fleet-sync` (`1.0.0`).
  - Utilidades opcionales locales `docker-qa/` en `qa-11x-fleet-sync` (`audit-sources`, `--include-matrix`, `--offline-trivy-db`, `--report-md`) y script opcional solo lectura `scripts/ecosystem-status.py` (Docker offline).

---

## 🚫 Fuera de Alcance / Decisiones de No-Hacer

- **Sin Código de Producto ni Checklists Duplicados en `qa-11x-ecosystem`:** Las tareas granulares viven en el `ROADMAP.{md,es.md}` propio de cada repositorio; los tutoriales y guías de instalación de usuario final viven en `qa-11x-website`.
- **Sin Instalador Remoto Global `curl | bash`:** Contradice la seguridad de cadena de suministro de QA-11X; la distribución usa canales nativos verificados (`npmjs` + MCP Registry, Docker Hub multi-arch, plantillas Git SHA-40 y paquetes `.deb` `Architecture: all` + `SHA256SUMS`).
- **Sin CI de Despliegue/Publicación Automática (`QA-GIT-GATE-01`), Sin Nueva Imagen OCI para `ci-adapters`, Sin Empaquetado PyPI para `fleet-sync`/`compliance-bundle`, Sin `.deb` para `qa-11x-bench` y Sin Nuevas Tools MCP Más Allá de `20`.**
