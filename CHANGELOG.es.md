<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Changelog — `qa-11x-ecosystem` (Registro Global de la Suite)

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CHANGELOG.md) · **Español (Espejo 1:1)**

Este archivo registra **hitos globales del ecosistema, cierres de olas, congelación de contratos cross-repo y cambios de gobernanza** en los `10` repositorios de la suite QA-11X. Los cambios detallados de cada proyecto permanecen en el `CHANGELOG.{md,es.md}` propio de cada repositorio.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/), y este repositorio se adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [Unreleased]

### Añadido
- **Ola 1 (`Hito 1`, Pasos 1–4) Graduada (Certificada Offline vía Docker Regla Cero Serializado, desbloqueando Ola 2):**
  - **Paso 1 — `qa-testing-blueprints` (`5916963`, Hito 43 graduado):** Aprobada `m43-cross-repo-contracts.spec.md`, publicados `5` JSON Schemas Draft 2020-12 en `.agents/schemas/` rastreados en `manifest.json` (`310` artefactos SHA-256, `20/20` tools MCP y `_budgets.py` intactos), añadido `schema_version: "1.0.0"` aditivo en `diagnose-session` (`case.json` y `--json`), emitidos `partialFingerprints.primaryLocationLineHash` SARIF 2.1.0 deterministas y verificados Vitest (`75/75`, `1047/1047`), Pytest (`460/460`, `99.25%`), BATS (`147/147`), `run-lab.sh all` y `certify_task_completion.sh`.
  - **Paso 2 — `qa-11x-fleet-sync` (`4016951`, Hito 1 `90%` completado offline):** Aprobada `v020-fleet-lock-and-enterprise.spec.md`, corregido re-anclaje `R2` post-`rotate --apply` (`fleet.lock.json` `"1.0"`), extraído `oci_transport.py` stdlib con limpieza de `Authorization` cross-host y rechazo SSRF privado/link-local, refactorizado caché XDG + `--manifest` externo + `readlink -f`, añadido `tests/lab/` (`0.03s` offline Huella Cero), `92/92` Pytest (`99.42%`), `10/10` BATS (`99.19%` kcov), `mutmut` `82.04%` MSI, FINOS CALM y `tier: "enterprise"`. *(Rotación viva multi-repo queda como paso manual del operador.)*
  - **Paso 3 — `qa-11x-lab` (`96806b7`, Hito 1 graduado):** Aprobada `v020-rule-zero-and-results-v12.spec.md`, eliminado `100%` de montajes `/var/run/docker.sock` (`graphs`/`images` orquestados secuencialmente en host), fijados digests `@sha256:` (`11/11` scripts con shebang en `100755`), migrado `benchmarks/agentic/` a `results.json` `"1.2.0"` con `arm_fingerprints` 64-hex y `claude|codex|custom` (`R4`), añadido FINOS CALM, elevado a `tier: "enterprise"`, creados espejos bilingües EN↔ES completos y aprobados `run-lab.sh all` (`22/22`), `benchmark-selftest` (`12/12`), `graphs` e `images` (`6/6`).
  - **Paso 4 — `qa-11x-website` (`bf9f957`, Hito 2 `80%` completado offline):** Aprobada `m2-enterprise-hygiene.spec.md`, restaurado `100755/+x` en los `23` scripts afectados (`QA-GIT-MODE-01`) preservando `.agents/scripts/`, rotados digests `@sha256:` (`base-node-ionic:26`, `base-python-uv:3.15`, `playwright:v1.65.2-noble` + `chrome-linux*/chrome`, `karatelabs:2.1.4`, `nginxinc/nginx-unprivileged:1.27-alpine` en puerto `8080`), sincronizado `upstream-snapshot.json` a `3.20.1` (`310` artefactos), añadido `.github/workflows/ci.yml` solo-verificación (`QA-GIT-GATE-01`), FINOS CALM, `tier: "enterprise"`, documentación bilingüe faltante y aprobados `QA_OFFLINE=1` Vitest (`73/73`, `100%` líneas / `97.01%` ramas), Playwright (`23/23`), LHCI, Karate (`3/3`), Stryker (`84.52%` MSI), BATS (`9/9`) y `certify_task_completion.sh` (`10/10`). *(Cutover vivo Cloudflare Pages queda como paso manual del operador.)*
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
