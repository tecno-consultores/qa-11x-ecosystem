<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🗼 `qa-11x-ecosystem` — Plano de Control Global

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](README.md) · **Español (Espejo 1:1)**

[![License: MIT](https://img.shields.io/badge/License-MIT-46b074.svg)](LICENSE)
[![Tier: Enterprise](https://img.shields.io/badge/QA--11X-Enterprise-22d3ee.svg)](.qa-11x.json)
[![Soberanía Local](https://img.shields.io/badge/Policy-QA--GIT--GATE--01-0ea5e9.svg)](SECURITY.es.md)

**Plano de control global de coordinación, hoja de ruta acíclica por olas, registro de contratos compartidos, índice de especificaciones EARS cross-repo y changelog global de suite para los `10` repositorios del ecosistema QA-11X.**

> **¿Buscas documentación técnica y guías de instalación?** Visita el **Portal Unificado de Documentación 11X** en **[`docs-11x.tecnoconsultores.net/es/`](https://docs-11x.tecnoconsultores.net/es/qa-11x/repos/qa-11x-ecosystem/)** (`tecno-consultores/docs-11x`) y el Portal de Producto QA-11X en **[`qa-11x.tecnoconsultores.net/es/`](https://qa-11x.tecnoconsultores.net/es/)** (`tecno-consultores/qa-11x-website`). Este repositorio es el **plano de control de gobernanza y ejecución** para mantenedores y agentes IA — contiene cero código de aplicación y nunca duplica los checklists internos de cada repositorio.

---

## 🗺️ Mapa Oficial de los 10 Repositorios del Ecosistema

| Rol | Repositorio | Propósito | Canal(es) de Distribución |
| :--- | :--- | :--- | :--- |
| **Plano de Control** | [`tecno-consultores/qa-11x-ecosystem`](https://github.com/tecno-consultores/qa-11x-ecosystem) | Orden global por olas (`ROADMAP`), contratos compartidos (`CONTRACTS`), changelog de suite y specs EARS cross-repo | Git (`DOCS_ONLY` gobernanza) |
| **Motor Central** | [`tecno-consultores/qa-11x`](https://github.com/tecno-consultores/qa-11x) *(local: `qa-testing-blueprints`)* | Blueprints Estándar QA-11X (`18` stacks incl. `c-cpp`, `linux-kernel` e IaC doble motor OpenTofu/Terraform), `15` skills modulares, `20` tools MCP canónicas y `14` comandos CLI | `npmjs` (`@sinfallas/mcp-qa-11x`) + MCP Registry |
| **Portal Público** | [`tecno-consultores/qa-11x-website`](https://github.com/tecno-consultores/qa-11x-website) | Portal oficial unificado de usuario final para toda la suite QA-11X (SSG bilingüe, `/ecosystem/`, `/benchmarks/`, `llms.txt`) | Cloudflare Pages (`https://qa-11x.tecnoconsultores.net/`) |
| **Laboratorio Ground-Truth** | [`tecno-consultores/qa-11x-lab`](https://github.com/tecno-consultores/qa-11x-lab) | Banco de pruebas multi-stack, ejecutor A/B opt-in (`benchmarks/agentic/`) y E2E encadenado de 9 repos (`E2E-01`/`E2E-02`) | Clone Git local + Docker Regla Cero |
| **Operaciones de Flota** | [`tecno-consultores/qa-11x-fleet-sync`](https://github.com/tecno-consultores/qa-11x-fleet-sync) | Verificador OCI local, certificador de contratos runtime y rotador atómico `@sha256:` (`53` imágenes) | Clone Git aparte + `.deb` (`Architecture: all`, `v1.3.1`) |
| **Adaptadores CI** | [`tecno-consultores/qa-11x-ci-adapters`](https://github.com/tecno-consultores/qa-11x-ci-adapters) | Plantillas CI solo-verificación para GitLab CI Components, Azure DevOps, Bitbucket y Forgejo/Gitea | Referencia Git/SHA-40 (GitHub directo + mirror GitLab) |
| **Cumplimiento** | [`tecno-consultores/qa-11x-compliance-bundle`](https://github.com/tecno-consultores/qa-11x-compliance-bundle) | Empaquetador determinista sin código fuente de evidencias NIST OSCAL 1.1.3, matriz de trazabilidad e in-toto/SLSA | Clone Git aparte + `.deb` (`Architecture: all`, `v1.2.3`) |
| **Hub de Gobernanza** | [`tecno-consultores/qa-11x-hub`](https://github.com/tecno-consultores/qa-11x-hub) | Portal self-hosted multi-tenant FastAPI + PG17 RLS + WORM + KeyDB + Vue 3 (cero subida de código fuente) | Docker Compose + Docker Hub (`sinfallas/qa-11x-hub-{api,web}`) |
| **Estudio Visual** | [`tecno-consultores/qa-11x-ui`](https://github.com/tecno-consultores/qa-11x-ui) | MCP App `SEP-1865` estrictamente solo-lectura en archivo único (`< 2 MiB`, `1` tool modelo) para Antigravity, VS Code y hosts MCP | `npmjs` (`@sinfallas/qa-11x-ui`) + MCP Registry |
| **Benchmarks** | [`tecno-consultores/qa-11x-bench`](https://github.com/tecno-consultores/qa-11x-bench) | Validador estadístico `$0` offline (`pass^k`, IC bootstrap), registro versionado y generador de `dist/leaderboard.json` | Clone Git local + alimenta `qa-11x-website` |

---

## 🧭 Documentos del Plano de Control

- **[`ROADMAP.es.md`](ROADMAP.es.md):** Ola activa, orden de ejecución de 12 pasos (`Ola 1 → Ola 2 → Ola 3`), dependencias cross-repo y compuertas de salida.
- **[`CONTRACTS.es.md`](CONTRACTS.es.md):** Registro de los `11` contratos compartidos, estado de congelación, reglas de compatibilidad y regresiones permanentes (`R1–R6`).
- **[`CHANGELOG.es.md`](CHANGELOG.es.md):** Registro global de lanzamientos de la suite documentando cierres de ola e hitos multi-repo.
- **[`docs/specs/ecosystem/README.es.md`](docs/specs/ecosystem/README.es.md):** Índice y política de autoría para especificaciones EARS (`REQ-NNN`) cross-repo.
- **[`AGENTS.md`](AGENTS.md):** Protocolo operativo obligatorio para agentes IA que trabajan en el workspace multi-repo.
- **[`TESTING.es.md`](TESTING.es.md)** y **[`SECURITY.es.md`](SECURITY.es.md):** Validación offline en Docker y garantías de seguridad y soberanía local (`QA-GIT-GATE-01`, `SEC-06`).
- **[`CONTRIBUTING.es.md`](CONTRIBUTING.es.md)** y **[`CODE_OF_CONDUCT.es.md`](CODE_OF_CONDUCT.es.md):** Guía de contribución (humana e IA) y normas de comunidad del Plano de Control.

---

## 🛡️ Invariantes Innegociables del Ecosistema

- **Soberanía Local (`QA-GIT-GATE-01`) y Empaquetado Manual en Launchpad.net:** Cero `git push` automático, cero workflows CI de despliegue o publicación (incluyendo cero GitHub Actions para `.deb`) y cero repositorios APT propios; las publicaciones (`npmjs`, MCP Registry, Docker Hub) se ejecutan localmente bajo aprobación explícita del operador, y los paquetes `.deb` de Debian/Ubuntu los construye y publica manualmente el operador en **Launchpad.net** a partir de payloads y manifiestos verificados de rutas/permisos/dependencias.
- **Regla Cero y Cero `docker.sock`:** Todo build, linter y prueba corre en contenedores Docker efímeros no-root fijados por `@sha256:` serializados `1` contenedor a la vez (`QA_MAX_CONCURRENT_CONTAINERS=1`, `--network none` offline).
- **Paridad Bilingüe Enterprise y Publicación Web:** Los `10` repositorios aplican `tier: "enterprise"`, documentación canónica en inglés (`*.md`) + espejo 1:1 en español (`*.es.md`), Living Roadmaps Patrón A, specs EARS Just-In-Time, laboratorios embebidos offline y publicación sincronizada en inglés (`/` canónico) + español (`/es/` espejo) de la documentación de cada proyecto en `qa-11x-website`.
- **Integración en Workspace:** Mantener `qa-11x-ecosystem` añadido al workspace multi-root del IDE para que toda nueva sesión IA cargue `AGENTS.md` automáticamente.

---

## Licencia

Licencia MIT — Copyright (C) 2026 Jesus Palencia (Creado en Tecno Consultores). Ver [LICENSE](LICENSE).
