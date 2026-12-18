<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🤝 Contribuir a `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](CONTRIBUTING.md) · **Español (Espejo 1:1)**

Gracias por contribuir al **Plano de Control del Ecosistema QA-11X** (`tecno-consultores/qa-11x-ecosystem`). Este repositorio coordina el orden de olas, los contratos compartidos, las especificaciones EARS cross-repo y el historial global de lanzamientos de los `10` repositorios de la suite QA-11X.

---

## 1. Límites Estrictos del Repositorio

- **Solo Gobernanza (`DOCS_ONLY`):** Nunca añadas código de aplicación, dependencias runtime, checklists duplicados por repositorio (viven en el `ROADMAP.{md,es.md}` propio de cada repo hermano) ni tutoriales de usuario final (pertenecen a `tecno-consultores/qa-11x-website`).
- **Agentes IA de Programación:** Los agentes autónomos que operen en el workspace multi-root deben seguir [AGENTS.md](AGENTS.md).

## 2. Cómo Proponer Cambios

1. **Actualizaciones de Olas y Contratos:** Mantén sincronizados [ROADMAP.es.md](ROADMAP.es.md), [CONTRACTS.es.md](CONTRACTS.es.md) y [CHANGELOG.es.md](CHANGELOG.es.md) junto con sus originales canónicos en inglés (`*.md`). Nunca marques como completado un paso consumidor de Ola 2/3 antes de que el contrato productor aguas arriba supere su compuerta de salida.
2. **Especificaciones EARS Cross-Repo (`2+` Repos):** Redacta nuevas specs cross-repo bajo [docs/specs/ecosystem/](docs/specs/ecosystem/README.es.md) con `Status: DRAFT`, `Origin: FORWARD`, cláusulas `REQ-NNN` medibles (incluyendo `Unwanted: IF ... THEN`) y sección `Out of Scope`. Obtén aprobación explícita del mantenedor (`DRAFT -> APPROVED`) antes de implementar código en repositorios hermanos.
3. **Paridad Bilingüe y Seguridad (`SEC-06`):** Todo documento humano `*.md` requiere un espejo 1:1 `*.es.md` con banner recíproco de idioma en líneas `1–10`, idéntico número de encabezados `H2`/`H3`, idénticos identificadores normativos (`QA-*`, `SEC-*`), cero enlaces relativos rotos y cero credenciales o rutas absolutas de host (`/home/...`, `/Users/...`).
4. **Soberanía Local (`QA-GIT-GATE-01`):** Usa Conventional Commits en inglés (`docs(ecosystem): ...`, `docs(specs): ...`). Nunca añadas flujos CI de despliegue, autopublicación o escritura automática.

## 3. Validación Offline Obligatoria (Rule Zero)

Antes de abrir un Pull Request o cerrar un commit local, ejecuta la validación Docker no-root pineada y offline documentada en [TESTING.es.md](TESTING.es.md) (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`):

```bash
PY_IMG="sinfallas/base-python-uv:3.15@sha256:b7b2fe03853e3e26229d3f61bb0a92ccfae3251b450eb402cd5f9c57e0e530f7"
docker run --rm --restart=no --network none --cap-drop=ALL --security-opt=no-new-privileges:true \
  -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$(pwd)/..:/ws:ro" "$PY_IMG" \
  python3 /ws/qa-testing-blueprints/.agents/scripts/verify_roadmap_consistency.py \
    --workspace /ws/qa-11x-ecosystem --require-living-roadmap
```

## 4. Código de Conducta y Seguridad

- Todas las personas participantes deben cumplir nuestro [Código de Conducta](CODE_OF_CONDUCT.es.md).
- Reporta vulnerabilidades de forma privada siguiendo [SECURITY.es.md](SECURITY.es.md) en lugar de abrir issues públicos.
