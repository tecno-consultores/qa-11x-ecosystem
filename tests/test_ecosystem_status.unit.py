# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
"""Offline unit tests for scripts/ecosystem-status.py (SPEC-ECOSYSTEM-V130-BACKLOG)."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "scripts" / "ecosystem-status.py"


def _load_status_module() -> Any:
    spec = importlib.util.spec_from_file_location("ecosystem_status", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["ecosystem_status"] = mod
    spec.loader.exec_module(mod)
    return mod


def _seed_nominal_repo(parent: Path, name: str, version: str = "1.2.3") -> Path:
    repo = parent / name
    (repo / "tests" / "lab").mkdir(parents=True)
    (repo / ".qa-11x.json").write_text(
        json.dumps(
            {
                "schemaVersion": 3,
                "tier": "enterprise",
                "roadmapPolicy": "living",
                "ruleZeroEphemeralDocker": True,
            }
        )
        + "\n",
        encoding="utf-8",
    )
    (repo / "CHANGELOG.md").write_text(
        f"# Changelog\n\n## [Unreleased]\n\n## [{version}] - 2026-12-24\n",
        encoding="utf-8",
    )
    (repo / "ROADMAP.md").write_text(
        "# Living Roadmap\n\n## Active\n\n- [ ] Pending task\n",
        encoding="utf-8",
    )
    (repo / "llms.txt").write_text("# llms index\n", encoding="utf-8")
    (repo / "AGENTS.md").write_text("# agents rules\n", encoding="utf-8")
    (repo / "tests" / "lab" / "run-lab.py").write_text("# stub\n", encoding="utf-8")
    return repo


def test_ecosystem_status_nominal_json_and_table(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-002: nominal workspace passes with compact ANSI-free JSON <= 2 KB and table."""
    mod = _load_status_module()
    _seed_nominal_repo(tmp_path, "qa-11x-alpha", "1.2.3")
    _seed_nominal_repo(tmp_path, "qa-11x-beta", "2.0.0")
    core = tmp_path / "qa-testing-blueprints"
    (core / ".agents" / "schemas").mkdir(parents=True)
    (core / "tests" / "lab").mkdir(parents=True)
    (core / "manifest.json").write_text(
        '{"schema_version":"1.0.0","blueprint_version":"3.24.2"}\n', encoding="utf-8"
    )
    (core / "CHANGELOG.md").write_text(
        "# Changelog\n\n## [3.24.2] - 2026-12-24\n", encoding="utf-8"
    )
    (core / "ROADMAP.md").write_text("# Living Roadmap\n", encoding="utf-8")
    (core / "llms.txt").write_text("# core\n", encoding="utf-8")
    (core / "AGENTS.md").write_text("# core rules\n", encoding="utf-8")
    (core / "tests" / "lab" / "run-lab.mjs").write_text("// stub\n", encoding="utf-8")
    (tmp_path / ".hidden").mkdir()
    (tmp_path / "unrelated-dir").mkdir()

    rc = mod.main(["--workspace", str(tmp_path), "--json"])
    assert rc == 0
    raw = capsys.readouterr().out.strip()
    assert "\n" not in raw
    assert "\x1b[" not in raw
    assert len(raw.encode("utf-8")) <= 2048
    payload = json.loads(raw)
    assert payload["ok"] is True
    assert payload["repos_checked"] == 3
    assert payload["violations_count"] == 0
    assert [r["repo"] for r in payload["repos"]] == [
        "qa-11x-alpha",
        "qa-11x-beta",
        "qa-testing-blueprints",
    ]
    assert payload["repos"][0]["version"] == "1.2.3"
    assert payload["repos"][2]["tier"] == "core"

    rc_tbl = mod.main(["--workspace", str(tmp_path)])
    assert rc_tbl == 0
    table = capsys.readouterr().out
    assert "qa-11x-alpha" in table
    assert "qa-testing-blueprints" in table
    assert "OK" in table

    # Truncation with --limit 1
    rc_lim = mod.main(["--workspace", str(tmp_path), "--json", "--limit", "1"])
    assert rc_lim == 0
    lim_doc = json.loads(capsys.readouterr().out)
    assert lim_doc["truncated"] is True
    assert lim_doc["remaining"] == 2


def test_ecosystem_status_degraded_violations_and_sec_path(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """REQ-002: detect roadmap 100%, budget overflow, dup JSON keys, missing lab & symlinks."""
    mod = _load_status_module()
    bad = _seed_nominal_repo(tmp_path, "qa-11x-broken", "1.0.0")
    (bad / "ROADMAP.md").write_text("# Roadmap\n| M1 | 100% |\n", encoding="utf-8")
    (bad / "llms.txt").write_text("x" * 5000, encoding="utf-8")
    (bad / "AGENTS.md").write_text("y" * 9000, encoding="utf-8")
    (bad / "tests" / "lab" / "run-lab.py").unlink()

    dup = tmp_path / "qa-11x-dup"
    dup.mkdir()
    (dup / ".qa-11x.json").write_text(
        '{"schemaVersion":3,"schemaVersion":3,"tier":"enterprise"}\n',
        encoding="utf-8",
    )

    rc = mod.main(["--workspace", str(tmp_path), "--json"])
    assert rc == 1
    doc = json.loads(capsys.readouterr().out)
    assert doc["ok"] is False
    assert doc["violations_count"] >= 5
    by_name = {r["repo"]: r["violations"] for r in doc["repos"]}
    assert "roadmap_ungraduated_100pct" in by_name["qa-11x-broken"]
    assert any(
        v.startswith("budget_exceeded_llms.txt") for v in by_name["qa-11x-broken"]
    )
    assert "missing_qa_lab_runner" in by_name["qa-11x-broken"]
    assert "invalid_qa11x_json" in by_name["qa-11x-dup"]

    # Missing workspace, empty workspace, and symlink workspace fail closed
    assert mod.main(["--workspace", str(tmp_path / "nonexistent"), "--json"]) == 1
    assert json.loads(capsys.readouterr().out)["ok"] is False

    empty_ws = tmp_path / "empty-ws"
    empty_ws.mkdir()
    assert mod.main(["--workspace", str(empty_ws)]) == 1
    assert "ERROR:" in capsys.readouterr().err

    sym_ws = tmp_path / "sym-ws"
    sym_ws.symlink_to(tmp_path)
    assert mod.main(["--workspace", str(sym_ws)]) == 1
    assert "SEC-PATH-01" in capsys.readouterr().err
