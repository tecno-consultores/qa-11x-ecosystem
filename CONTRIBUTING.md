<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores) -->

# 🤝 Contributing to `qa-11x-ecosystem`

> 🌐 **Language:** **English (Canonical)** · [🇪🇸 Leer en Español](CONTRIBUTING.es.md)

Thank you for contributing to the **QA-11X Ecosystem Control Plane** (`tecno-consultores/qa-11x-ecosystem`). This repository coordinates wave ordering, shared contracts, cross-repo EARS specifications, and suite-level release history across all `10` repositories of the QA-11X suite.

---

## 1. Strict Repository Boundaries

- **Governance Only (`DOCS_ONLY`):** Never add application code, runtime dependencies, duplicated per-repository task checklists (they live in each sibling repo's `ROADMAP.{md,es.md}`), or end-user tutorials (they belong in `tecno-consultores/qa-11x-website`).
- **AI Coding Agents:** Autonomous agents working across the multi-root workspace must follow [AGENTS.md](AGENTS.md).

## 2. How to Propose Changes

1. **Wave & Contract Updates:** Keep [ROADMAP.md](ROADMAP.md), [CONTRACTS.md](CONTRACTS.md), and [CHANGELOG.md](CHANGELOG.md) synchronized with their 1:1 Spanish mirrors (`*.es.md`). Never mark a downstream Wave 2/3 consumer step complete before its upstream producer contract passes its exit gate.
2. **Cross-Repo EARS Specifications (`2+` Repos):** Draft new cross-repo specs under [docs/specs/ecosystem/](docs/specs/ecosystem/README.md) with `Status: DRAFT`, `Origin: FORWARD`, measurable `REQ-NNN` clauses (including `Unwanted: IF ... THEN`), and an `Out of Scope` section. Obtain explicit maintainer approval (`DRAFT -> APPROVED`) before implementing code in sibling repositories.
3. **Bilingual Parity & Security (`SEC-06`):** Every human-facing `*.md` document requires a 1:1 `*.es.md` mirror with reciprocal language banners in lines `1–10`, identical `H2`/`H3` counts, identical normative IDs (`QA-*`, `SEC-*`), zero broken relative links, and zero credentials or local host paths (`/home/...`, `/Users/...`).
4. **Local Sovereignty (`QA-GIT-GATE-01`):** Use Conventional Commits in English (`docs(ecosystem): ...`, `docs(specs): ...`). Never add deploy, auto-publish, or write-back CI workflows.

## 3. Mandatory Offline Validation (Rule Zero)

Before opening a Pull Request or finalizing a local commit, run the pinned offline non-root Docker validation documented in [TESTING.md](TESTING.md) (`--rm --restart=no --network none --cap-drop=ALL`, `QA_MAX_CONCURRENT_CONTAINERS=1`):

```bash
PY_IMG="sinfallas/base-python-uv:3.15@sha256:af07117bff4fe45e86f38e474ad16b45c8fd7e20b07952d1ec6d9d8a85b78653"
docker run --rm --restart=no --network none --cap-drop=ALL --security-opt=no-new-privileges:true \
  -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$(pwd)/..:/ws:ro" "$PY_IMG" \
  python3 /ws/qa-testing-blueprints/.agents/scripts/verify_roadmap_consistency.py \
    --workspace /ws/qa-11x-ecosystem --require-living-roadmap
```

## 4. Code of Conduct & Security

- All participants must abide by our [Code of Conduct](CODE_OF_CONDUCT.md).
- Report security issues privately following [SECURITY.md](SECURITY.md) rather than opening public issues.
