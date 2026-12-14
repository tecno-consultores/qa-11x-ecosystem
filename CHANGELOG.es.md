<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Changelog — `qa-11x-ecosystem` (Registro Global de la Suite)

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CHANGELOG.md) · **Español (Espejo 1:1)**

Este archivo registra **hitos globales del ecosistema, cierres de olas, congelación de contratos cross-repo y cambios de gobernanza** en los `10` repositorios de la suite QA-11X. Los cambios detallados de cada proyecto permanecen en el `CHANGELOG.{md,es.md}` propio de cada repositorio.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/), y este repositorio se adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [Unreleased]

### Añadido
- Completada la cobertura `10/10` de archivos bilingües de gobernanza comunitaria (`CONTRIBUTING.{md,es.md}` y `CODE_OF_CONDUCT.{md,es.md}`) en los 8 repositorios restantes de la suite (`qa-11x-bench`, `qa-11x-ci-adapters`, `qa-11x-compliance-bundle`, `qa-11x-fleet-sync`, `qa-11x-hub`, `qa-11x-ui`, `qa-11x-lab`, `qa-11x-website`).
- Añadidos los documentos bilingües de comunidad y contribución [`CONTRIBUTING.md`](CONTRIBUTING.md) / [`CONTRIBUTING.es.md`](CONTRIBUTING.es.md) y [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) / [`CODE_OF_CONDUCT.es.md`](CODE_OF_CONDUCT.es.md) adaptados al Plano de Control `DOCS_ONLY`.
- Aprobada la especificación EARS cross-repo [`docs/specs/ecosystem/wave1-shared-contracts.spec.md`](docs/specs/ecosystem/wave1-shared-contracts.spec.md) (`SPEC-ECOSYSTEM-WAVE1-SHARED-CONTRACTS`, `REQ-001..REQ-012`, `Status: APPROVED`) fijando todas las fronteras `A <-> B` (`R1–R6`), aislamiento Rule Zero, umbrales de pruebas/cobertura/mutación QA-11X, laboratorios embebidos/E2E, paridad documental bilingüe y soberanía `QA-GIT-GATE-01`.

### Corregido
- Reemplazadas las rutas absolutas locales en `AGENTS.md`, `ROADMAP.md` y `ROADMAP.es.md` por `<workspace-root>/qa-11x-ecosystem` para cumplir la higiene de rutas de host definida en `SECURITY.es.md` (`SEC-06`).

## [0.1.0] - 2026-12-13

### Añadido
- **Bootstrap del Plano de Control Global (`AGENTS.md`, `.qa-11x.json`, `README.{md,es.md}`, `ROADMAP.{md,es.md}`, `CONTRACTS.{md,es.md}`, `SECURITY.{md,es.md}`, `TESTING.{md,es.md}`, `docs/specs/ecosystem/README.{md,es.md}`):**
  - Establecido `tecno-consultores/qa-11x-ecosystem` como el Plano de Control `tier: "enterprise"` dedicado que separa la coordinación global del motor central (`qa-testing-blueprints`), el portal unificado de usuario final (`qa-11x-website`) y el laboratorio E2E (`qa-11x-lab`).
  - Documentado el inventario base del ecosistema (`qa-11x` `v3.20.1`, `qa-11x-website` `v1.1.0`, `qa-11x-lab` y los `6` satélites `v0.1.0`: `qa-11x-fleet-sync`, `qa-11x-ci-adapters`, `qa-11x-compliance-bundle`, `qa-11x-hub`, `qa-11x-ui`, `qa-11x-bench`).
  - Codificados el plan acíclico de 12 pasos (`Ola 1 → Ola 2 → Ola 3`), el Registro de `11` Contratos Compartidos (`R1–R6`), la política de especificaciones EARS Just-In-Time, la paridad bilingüe `enterprise` (`10/10` repos) y los canales locales de distribución (`npmjs` + MCP Registry, Docker Hub multi-arch, plantillas CI en Git y paquetes `.deb` `Architecture: all` bajo `QA-GIT-GATE-01`).
