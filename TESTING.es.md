<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Verificación y Pruebas (`TESTING.es.md`) — `qa-11x-ecosystem`

> 🌐 **Idioma:** [🇺🇸 English (Canonical)](TESTING.md) · **Español (Espejo 1:1)**

## Validación Offline bajo Regla Cero

Dado que `qa-11x-ecosystem` es un Plano de Control puramente de gobernanza (`DOCS_ONLY`), la verificación se enfoca en **integridad Patrón A del Living Roadmap, paridad bilingüe EN↔ES y coherencia de contratos cross-repo** dentro de Docker efímero no-root fijado por `@sha256:` (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`):

```bash
PY_IMG="sinfallas/base-python-uv:3.15@sha256:b7b2fe03853e3e26229d3f61bb0a92ccfae3251b450eb402cd5f9c57e0e530f7"
docker run --rm --restart=no --network none --cap-drop=ALL --security-opt=no-new-privileges:true \
  -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$(pwd)/..:/ws:ro" "$PY_IMG" \
  python3 /ws/qa-testing-blueprints/.agents/scripts/verify_roadmap_consistency.py \
    --workspace /ws/qa-11x-ecosystem --require-living-roadmap
```

## Lista de Verificación

- **Consistencia Patrón A:** `verify_roadmap_consistency.py --require-living-roadmap` pasa con `0` errores en `ROADMAP.md` y `ROADMAP.es.md`.
- **Paridad Bilingüe (Spec 19):** Cada par `*.md` / `*.es.md` comparte banners recíprocos en líneas `1–10`, conteo exacto de `H2`/`H3`, IDs normativos (`QA-*`, `SEC-*`) idénticos y `0` enlaces relativos rotos.
- **Verificación de Ejecución Cross-Repo:** La ejecución real de código y contratos en los `9` repositorios funcionales se certifica mediante `../qa-11x-lab/harness/run-lab.sh ecosystem` (`E2E-01` y `E2E-02`).
