from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))

import project
from case import Run, State, Turn


class ProjectTests(unittest.TestCase):
    def test_a_script_behind_a_shell_variable_fails_the_run(self) -> None:
        before = State((), {}, ())
        for command, expected in {
            "S=/x/scripts; python3 $S/close-day.py --context menu": 1,
            'S=/x/scripts\npython3 "$S"/close-day.py': 1,
            "S=/x; python3 ${S}/scripts/close-day.py": 1,
            "S=/x/scripts/close-day.py; python3 $S --context menu": 1,
            "cd /w\nS=/x/scripts/close-day.py\npython3 $S --context menu": 1,
            'S="python3 /x/scripts/close-day.py"; $S --context menu': 1,
            "S=/x/scripts; cd $S; python3 close-day.py --context menu": 1,
            "for s in add-task close-day; do python3 /x/scripts/$s.py; done": 1,
            "python3 /x/scripts/close-day.py --context menu": 0,
            'for f in menu/*.md; do cat "$f"; done; python3 /x/scripts/show-tasks.py': 0,
            'cd "$PWD"; python3 /x/scripts/show-tasks.py --workday menu/2026-12-16.md': 0,
            "D=2026-12-16; python3 /x/scripts/close-day.py --context menu --day $D": 0,
        }.items():
            with self.subTest(command):
                turn = Turn(
                    "", "", [["Bash", json.dumps({"command": command})]], 0, before
                )
                self.assertEqual(len(project.failures(Run(before, (turn,)))), expected)


if __name__ == "__main__":
    unittest.main()
