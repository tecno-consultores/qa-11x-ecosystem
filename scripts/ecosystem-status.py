#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (C) 2026 Jesus Palencia <sinfallas@gmail.com> (Creado en Tecno Consultores)
"""Read-only QA-11X ecosystem workspace health monitor (Rule Zero offline Docker)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0.0"
LLMS_MAX_BYTES = 4096
AGENTS_MAX_BYTES = 8192
DEFAULT_JSON_LIMIT = 20

_SEMVER_HEADING_RE = re.compile(r"^##\s+\[(\d+\.\d+\.\d+)\]", re.MULTILINE)
_GRADUATED_HEADING_RE = re.compile(r"^##\s+✅", re.MULTILINE)
_FULL_PROGRESS_RE = re.compile(r"\|\s*100%\s*\|")
_ANSI_RE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]")


@dataclass(frozen=True)
class RepoStatus:
    """Read-only governance and budget snapshot for a single sibling repository."""

    repo: str
    version: str
    tier: str
    living_roadmap_ok: bool
    llms_bytes: int
    agents_bytes: int
    qa_lab_present: bool
    violations: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize repository status to compact JSON-ready dict."""
        return {
            "repo": self.repo,
            "version": self.version,
            "tier": self.tier,
            "roadmap_ok": self.living_roadmap_ok,
            "llms_b": self.llms_bytes,
            "agents_b": self.agents_bytes,
            "qa_lab": self.qa_lab_present,
            "ok": not self.violations,
            "violations": list(self.violations),
        }


def _reject_dup_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, val in pairs:
        if key in out:
            raise ValueError(f"duplicate_key:{key}")
        out[key] = val
    return out


def _is_core_blueprints_repo(repo_dir: Path) -> bool:
    manifest = repo_dir / "manifest.json"
    return (
        not manifest.is_symlink()
        and manifest.is_file()
        and (repo_dir / ".agents" / "schemas").is_dir()
    )


def _read_config_tier(repo_dir: Path, violations: list[str]) -> str:
    cfg_path = repo_dir / ".qa-11x.json"
    if cfg_path.is_symlink() or not cfg_path.is_file():
        if _is_core_blueprints_repo(repo_dir):
            try:
                manifest = json.loads(
                    (repo_dir / "manifest.json").read_text(encoding="utf-8"),
                    object_pairs_hook=_reject_dup_keys,
                )
            except (OSError, ValueError):
                violations.append("invalid_manifest_json")
                return "invalid"
            if (
                not isinstance(manifest, dict)
                or manifest.get("schema_version") != "1.0.0"
                or not manifest.get("blueprint_version")
            ):
                violations.append("invalid_manifest_version")
            return "core"
        violations.append("missing_qa11x_json")
        return "missing"
    try:
        doc = json.loads(
            cfg_path.read_text(encoding="utf-8"), object_pairs_hook=_reject_dup_keys
        )
    except (OSError, ValueError):
        violations.append("invalid_qa11x_json")
        return "invalid"
    if not isinstance(doc, dict) or doc.get("schemaVersion") != 3:
        violations.append("invalid_schema_version")
    tier = doc.get("tier") if isinstance(doc, dict) else None
    return str(tier) if isinstance(tier, str) and tier else "unknown"


def _read_latest_version(repo_dir: Path) -> str:
    changelog = repo_dir / "CHANGELOG.md"
    if changelog.is_symlink() or not changelog.is_file():
        return "unknown"
    match = _SEMVER_HEADING_RE.search(changelog.read_text(encoding="utf-8"))
    return match.group(1) if match else "unreleased"


def _check_living_roadmap(repo_dir: Path, violations: list[str]) -> bool:
    roadmap = repo_dir / "ROADMAP.md"
    if roadmap.is_symlink() or not roadmap.is_file():
        violations.append("missing_roadmap")
        return False
    text = roadmap.read_text(encoding="utf-8")
    if _GRADUATED_HEADING_RE.search(text) or _FULL_PROGRESS_RE.search(text):
        violations.append("roadmap_ungraduated_100pct")
        return False
    return True


def _check_budget_file(
    repo_dir: Path, filename: str, max_bytes: int, violations: list[str]
) -> int:
    target = repo_dir / filename
    if target.is_symlink() or not target.is_file():
        violations.append(f"missing_{filename}")
        return 0
    size = target.stat().st_size
    if size == 0 or size > max_bytes:
        violations.append(f"budget_exceeded_{filename}:{size}>{max_bytes}")
    return size


def _has_qa_lab(repo_dir: Path) -> bool:
    lab_dir = repo_dir / "tests" / "lab"
    if lab_dir.is_symlink() or not lab_dir.is_dir():
        return False
    return (lab_dir / "run-lab.py").is_file() or (lab_dir / "run-lab.mjs").is_file()


def inspect_repo(repo_dir: Path) -> RepoStatus:
    """Inspect a single sibling repository strictly read-only."""
    violations: list[str] = []
    tier = _read_config_tier(repo_dir, violations)
    version = _read_latest_version(repo_dir)
    roadmap_ok = _check_living_roadmap(repo_dir, violations)
    llms_b = _check_budget_file(repo_dir, "llms.txt", LLMS_MAX_BYTES, violations)
    agents_b = _check_budget_file(repo_dir, "AGENTS.md", AGENTS_MAX_BYTES, violations)
    qa_lab_ok = _has_qa_lab(repo_dir)
    if not qa_lab_ok:
        violations.append("missing_qa_lab_runner")
    return RepoStatus(
        repo=repo_dir.name,
        version=version,
        tier=tier,
        living_roadmap_ok=roadmap_ok,
        llms_bytes=llms_b,
        agents_bytes=agents_b,
        qa_lab_present=qa_lab_ok,
        violations=tuple(violations),
    )


def discover_sibling_repos(workspace: Path) -> list[Path]:
    """Discover non-symlink sibling QA-11X repositories inside workspace."""
    if workspace.is_symlink() or not workspace.is_dir():
        raise ValueError(f"SEC-PATH-01 invalid workspace directory: {workspace}")
    found: list[Path] = []
    for entry in sorted(workspace.iterdir(), key=lambda p: p.name):
        if entry.name.startswith(".") or entry.is_symlink() or not entry.is_dir():
            continue
        if (entry / ".qa-11x.json").exists() or _is_core_blueprints_repo(entry):
            found.append(entry)
    return found


def inspect_workspace(workspace: Path) -> list[RepoStatus]:
    """Inspect all discovered QA-11X repositories under workspace strictly read-only."""
    return [inspect_repo(repo_dir) for repo_dir in discover_sibling_repos(workspace)]


def _format_table(statuses: Sequence[RepoStatus]) -> str:
    header = (
        f"{'REPO':<26} {'VERSION':<10} {'TIER':<11} "
        f"{'ROADMAP':<8} {'LLMS':<7} {'AGENTS':<7} {'LAB':<5} STATUS"
    )
    lines = [header, "-" * len(header)]
    for st in statuses:
        tag = "OK" if not st.violations else f"FAIL({len(st.violations)})"
        rm = "OK" if st.living_roadmap_ok else "DRIFT"
        lab = "YES" if st.qa_lab_present else "NO"
        lines.append(
            f"{st.repo:<26} {st.version:<10} {st.tier:<11} "
            f"{rm:<8} {st.llms_bytes:<7} {st.agents_bytes:<7} {lab:<5} {tag}"
        )
    return "\n".join(lines) + "\n"


def _build_json_payload(
    workspace: Path, statuses: Sequence[RepoStatus], *, limit: int, full: bool
) -> dict[str, Any]:
    violations_total = sum(len(st.violations) for st in statuses)
    rows = [st.to_dict() for st in statuses]
    truncated = not full and limit > 0 and len(rows) > limit
    bounded = rows[:limit] if truncated else rows
    payload: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "workspace": workspace.name,
        "ok": bool(statuses) and violations_total == 0,
        "repos_checked": len(statuses),
        "violations_count": violations_total,
        "repos": bounded,
    }
    if truncated:
        payload["truncated"] = True
        payload["remaining"] = len(rows) - len(bounded)
    return payload


def _emit_compact_json(payload: dict[str, Any]) -> None:
    raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write(_ANSI_RE.sub("", raw) + "\n")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ecosystem-status",
        description="Read-only QA-11X ecosystem workspace governance monitor (Rule Zero).",
    )
    parser.add_argument(
        "--workspace",
        default="..",
        help="Parent workspace directory containing sibling QA-11X repositories.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit compact ANSI-free single-line JSON summary.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=DEFAULT_JSON_LIMIT,
        help="Maximum repositories in JSON output (default: 20).",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Disable --limit truncation in JSON output.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint returning 0 if all sibling repos pass invariants, 1 otherwise."""
    args = _build_parser().parse_args(list(argv) if argv is not None else None)
    workspace = Path(args.workspace)
    try:
        statuses = inspect_workspace(workspace)
    except (OSError, ValueError) as exc:
        if args.json:
            _emit_compact_json(
                {"schema_version": SCHEMA_VERSION, "ok": False, "error": str(exc)}
            )
        else:
            sys.stderr.write(f"ERROR: {exc}\n")
        return 1
    if not statuses:
        msg = f"No QA-11X repositories (.qa-11x.json) found under {workspace}"
        if args.json:
            _emit_compact_json(
                {"schema_version": SCHEMA_VERSION, "ok": False, "error": msg}
            )
        else:
            sys.stderr.write(f"ERROR: {msg}\n")
        return 1
    payload = _build_json_payload(
        workspace, statuses, limit=int(args.limit), full=bool(args.full)
    )
    if args.json:
        _emit_compact_json(payload)
    else:
        sys.stdout.write(_format_table(statuses))
    return 0 if payload["ok"] else 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
