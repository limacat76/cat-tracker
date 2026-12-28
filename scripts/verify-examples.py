#!/usr/bin/env python3
"""Copy the design examples, run close-day, and compare with the expected files."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
EXAMPLES = ROOT / "tests" / "examples"
HARNESS_ENV_KEYS = (
    "GROK_HOME",
    "GROK_AGENT",
    "CLAUDE_CONFIG_DIR",
    "CLAUDECODE",
    "CURSOR_AGENT",
    "CURSOR_TRACE_ID",
)


def isolated_env(home: Path) -> dict[str, str]:
    env = os.environ.copy()
    for key in HARNESS_ENV_KEYS:
        env.pop(key, None)
    env["HOME"] = str(home)
    env["GROK_HOME"] = str(home / "grok")
    env["CLAUDE_CONFIG_DIR"] = str(home / "claude")
    env["CAT_TRACKER_TODAY"] = "2026-12-18"
    return env


def run_close(stream: Path, cwd: Path, env: dict[str, str]) -> None:
    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPTS / "close-day.py"),
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
        ],
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(result.stderr or result.stdout)


def main() -> int:
    tmp = Path(tempfile.mkdtemp())
    home = Path(tempfile.mkdtemp())
    try:
        env = isolated_env(home)
        jira = tmp / "JIRA-910623"
        chapter = tmp / "write-chapter"
        shutil.copytree(EXAMPLES / "JIRA-910623", jira)
        shutil.copytree(EXAMPLES / "write-chapter", chapter)
        run_close(jira, tmp, env)
        run_close(chapter, tmp, env)
        closed = (jira / "2026-12-18.md").read_text(encoding="utf-8")
        dest = (jira / "2026-12-21.md").read_text(encoding="utf-8")
        if "⭐️" not in closed.splitlines()[0]:
            raise SystemExit("JIRA closed headline is not a star")
        if "- [ ]" in closed:
            raise SystemExit("JIRA closed day still has an open checkbox")
        if (
            "calcolare la radice quadrata" not in dest
            or "rivedere il testo" not in dest
        ):
            raise SystemExit("JIRA destination is missing moved tasks")
        expected_closed = (
            EXAMPLES / "write-chapter" / "dopo-close-day-2026-12-18.md"
        ).read_text(encoding="utf-8")
        expected_dest = (
            EXAMPLES / "write-chapter" / "dopo-close-day-2026-12-21.md"
        ).read_text(encoding="utf-8")
        got_closed = (chapter / "2026-12-18.md").read_text(encoding="utf-8")
        got_dest = (chapter / "2026-12-21.md").read_text(encoding="utf-8")
        if got_closed != expected_closed:
            raise SystemExit("write-chapter closed day does not match the example")
        if got_dest != expected_dest:
            raise SystemExit("write-chapter destination does not match the example")
        print("examples ok")
        return 0
    finally:
        shutil.rmtree(tmp)
        shutil.rmtree(home)


if __name__ == "__main__":
    raise SystemExit(main())
