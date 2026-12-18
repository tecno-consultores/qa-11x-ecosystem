<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# Verification & Testing (`TESTING.md`) — `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](TESTING.es.md)

## Rule Zero Offline Validation

Because `qa-11x-ecosystem` is a pure governance Control Plane (`DOCS_ONLY`), verification focuses on **Pattern A living roadmap integrity, bilingual EN↔ES parity, and cross-repo contract consistency** inside pinned non-root ephemeral Docker (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`):

```bash
PY_IMG="sinfallas/base-python-uv:3.15@sha256:b7b2fe03853e3e26229d3f61bb0a92ccfae3251b450eb402cd5f9c57e0e530f7"
docker run --rm --restart=no --network none --cap-drop=ALL --security-opt=no-new-privileges:true \
  -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$(pwd)/..:/ws:ro" "$PY_IMG" \
  python3 /ws/qa-testing-blueprints/.agents/scripts/verify_roadmap_consistency.py \
    --workspace /ws/qa-11x-ecosystem --require-living-roadmap
```

## Validation Checklist

- **Pattern A Consistency:** `verify_roadmap_consistency.py --require-living-roadmap` passes with `0` errors across `ROADMAP.md` and `ROADMAP.es.md`.
- **Bilingual Parity (Spec 19):** Every `*.md` / `*.es.md` pair shares reciprocal banners in lines `1–10`, identical `H2`/`H3` counts, identical normative IDs (`QA-*`, `SEC-*`), and `0` broken relative links.
- **Cross-Repo Execution Verification:** Actual code and contract execution across the `9` functional repositories is certified via `../qa-11x-lab/harness/run-lab.sh ecosystem` (`E2E-01` and `E2E-02`).
