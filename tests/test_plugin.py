from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
SKILLS = ROOT / "skills"
DOCS = ROOT / "docs"
EXAMPLES = ROOT / "tests" / "examples"

HARNESS_ENV_KEYS = (
    "GROK_HOME",
    "GROK_AGENT",
    "CLAUDE_CONFIG_DIR",
    "CLAUDECODE",
    "CURSOR_AGENT",
    "CURSOR_TRACE_ID",
)


def isolated_env(home: Path, extra: dict | None = None) -> dict[str, str]:
    merged = os.environ.copy()
    for key in HARNESS_ENV_KEYS:
        merged.pop(key, None)
    merged["HOME"] = str(home)
    merged["GROK_HOME"] = str(home / "grok")
    merged["CLAUDE_CONFIG_DIR"] = str(home / "claude")
    merged["CAT_TRACKER_TODAY"] = "2026-12-18"
    if extra:
        merged.update(extra)
    return merged


def run_script(
    name: str,
    *args: str,
    cwd: Path,
    env: dict | None = None,
):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / name), *args],
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )


def heading_anchors(path: Path) -> set[str]:
    """The names that a link can use after `#`, as GitHub makes them."""
    headings = re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.MULTILINE)
    return {
        re.sub(r"[^\w\- ]", "", heading.lower()).strip().replace(" ", "-")
        for heading in headings
    }


class PluginTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.home = Path(tempfile.mkdtemp())
        self.cwd = Path(tempfile.mkdtemp())
        self.env = isolated_env(self.home)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)
        shutil.rmtree(self.home)
        shutil.rmtree(self.cwd)

    def run_plugin(
        self, name: str, *args: str, cwd: Path | None = None, env: dict | None = None
    ):
        return run_script(name, *args, cwd=cwd or self.cwd, env=env or self.env)

    def copy_example(self, name: str) -> Path:
        dest = self.tmp / name
        shutil.copytree(EXAMPLES / name, dest)
        return dest

    def write_day(self, stream: Path, day: str, icon: str, *tasks: str) -> Path:
        stream.mkdir(parents=True, exist_ok=True)
        path = stream / f"{day}.md"
        lines = [f"{stream.name} - {day} - {icon}", "", *tasks, ""]
        path.write_text("\n".join(lines), encoding="utf-8")
        return path

    def run_on(self, today: str, name: str, *args: str, cwd: Path | None = None):
        env = {**self.env, "CAT_TRACKER_TODAY": today}
        return self.run_plugin(name, *args, cwd=cwd, env=env)

    def stream_files(self, stream: Path) -> dict[str, bytes]:
        return {path.name: path.read_bytes() for path in stream.iterdir()}

    def task_lines(self, path: Path) -> list[str]:
        lines = path.read_text(encoding="utf-8").splitlines()
        return [line for line in lines if line.lstrip().startswith("- [")]

    def open_day(self, *tasks: str) -> Path:
        return self.write_day(self.tmp / "demo", "2026-12-28", "😺", *tasks)

    def on_day(self, name: str, workday: Path, *args: str):
        return self.run_plugin(name, "--workday", str(workday), *args)

    def test_add_task_done_marks_only_the_preceding_text(self) -> None:
        workday = self.write_day(self.tmp / "demo", "2026-12-28", "😺", "- [ ] old")
        result = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--text",
            "wash the hippo",
            "--out",
            "report.md",
            "--done",
            "--text",
            "walk the goldfish",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            self.task_lines(workday),
            [
                "- [ ] 1: old",
                "- [x] 2: wash the hippo out: `report.md`",
                "- [ ] 3: walk the goldfish",
            ],
        )

    def test_done_without_text_is_refused(self) -> None:
        workday = self.write_day(self.tmp / "demo", "2026-12-28", "😺", "- [ ] old")
        before = workday.read_bytes()
        result = self.run_plugin(
            "add-task.py", "--workday", str(workday), "--done", "--text", "x"
        )
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr, "--done needs a preceding --text\n")
        self.assertEqual(workday.read_bytes(), before)

    def test_start_tracker_accepts_done(self) -> None:
        stream = self.tmp / "demo"
        result = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--text",
            "wash the hippo",
            "--done",
            "--text",
            "walk the goldfish",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            self.task_lines(stream / "2026-12-18.md"),
            ["- [x] 1: wash the hippo", "- [ ] 2: walk the goldfish"],
        )

    def test_add_task_and_reopen_refuse_a_closed_day(self) -> None:
        for name, *args in (
            ("add-task.py", "--text", "x"),
            ("check-task.py", "--task", "1", "--reopen"),
        ):
            with self.subTest(script=name):
                stream = self.tmp / name / "JIRA-910623"
                workday = self.write_day(stream, "2026-12-28", "⭐️", "- [x] old")
                before = workday.read_bytes()
                command = (name, "--workday", "JIRA-910623/2026-12-28.md", *args)

                alone = self.run_plugin(*command, cwd=stream.parent)
                self.assertEqual(alone.returncode, 1)
                self.assertEqual(alone.stderr, "JIRA-910623/2026-12-28.md is closed\n")

                self.write_day(stream, "2026-12-29", "😺", "- [ ] new")
                with_open_day = self.run_plugin(*command, cwd=stream.parent)
                self.assertEqual(with_open_day.returncode, 1)
                self.assertEqual(
                    with_open_day.stderr,
                    "JIRA-910623/2026-12-28.md is closed; the open day is 2026-12-29\n",
                )
                self.assertEqual(workday.read_bytes(), before)

    def test_start_tracker_refuses_a_second_open_day(self) -> None:
        stream = self.tmp / "JIRA-910623"
        self.write_day(stream, "2026-12-17", "😺", "- [ ] old")
        for day in ((), ("--day", "2026-12-21")):
            with self.subTest(day=day):
                result = self.run_plugin(
                    "start-tracker.py", "--context", str(stream), "--text", "x", *day
                )
                self.assertEqual(result.returncode, 1)
                self.assertEqual(
                    result.stderr,
                    "JIRA-910623 already has an open day: 2026-12-17\n",
                )
        self.assertEqual(
            [path.name for path in stream.iterdir()],
            ["2026-12-17.md"],
        )

    def test_start_tracker_without_day_skips_closed_days(self) -> None:
        cases = (
            ("2026-12-18", (), "2026-12-18"),
            ("2026-12-19", (), "2026-12-19"),
            ("2026-12-18", ("2026-12-18",), "2026-12-21"),
            ("2026-12-18", ("2026-12-18", "2026-12-21"), "2026-12-22"),
        )
        for number, (today, closed, expected) in enumerate(cases):
            with self.subTest(today=today, closed=closed):
                stream = self.tmp / f"demo-{number}"
                for day in closed:
                    self.write_day(stream, day, "⭐️", "- [x] old")
                result = self.run_on(
                    today, "start-tracker.py", "--context", str(stream), "--text", "x"
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    self.task_lines(stream / f"{expected}.md"), ["- [ ] 1: x"]
                )

    def test_start_tracker_ignores_dated_notes_of_other_tools(self) -> None:
        stream = self.tmp / "notes"
        stream.mkdir()
        note = stream / "2026-12-17.md"
        note.write_text("# Cose da fare 🐶\n\n- [ ] x\n", encoding="utf-8")
        result = self.run_plugin(
            "start-tracker.py", "--context", str(stream), "--text", "x"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((stream / "2026-12-18.md").is_file())

    def test_close_day_late_never_moves_work_to_the_past(self) -> None:
        cases = (
            ("2026-12-17", (), "2026-12-18"),
            ("2026-12-28", (), "2026-12-28"),
            ("2026-12-27", (), "2026-12-28"),
            ("2026-12-28", ("2026-12-28",), "2026-12-29"),
            ("2026-12-18", ("2026-12-18",), "2026-12-21"),
        )
        for number, (today, closed, expected) in enumerate(cases):
            with self.subTest(today=today, closed=closed):
                stream = self.tmp / f"late-{number}"
                self.write_day(stream, "2026-12-17", "😺", "- [ ] x")
                for day in closed:
                    self.write_day(stream, day, "⭐️", "- [x] old")
                result = self.run_on(
                    today,
                    "close-day.py",
                    "--context",
                    str(stream),
                    "--day",
                    "2026-12-17",
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, f"closed 2026-12-17 -> {expected}\n")
                self.assertEqual(
                    self.task_lines(stream / f"{expected}.md"), ["- [ ] 1: x"]
                )

    def test_close_day_late_skips_an_open_sunday(self) -> None:
        stream = self.tmp / "demo"
        self.write_day(stream, "2026-12-17", "😺", "- [ ] late work")
        sunday = self.write_day(stream, "2026-12-27", "😺", "- [ ] 1: sunday work")
        result = self.run_on(
            "2026-12-27",
            "close-day.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-17",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "closed 2026-12-17 -> 2026-12-28\n")
        self.assertEqual(
            self.task_lines(stream / "2026-12-28.md"), ["- [ ] 1: late work"]
        )
        self.assertEqual(self.task_lines(sunday), ["- [ ] 1: sunday work"])

    def test_close_day_without_day_chooses_the_days(self) -> None:
        cases = {
            "today open, and an older open day": (
                "2026-12-30",
                {
                    "2026-12-28": ("😺", "- [ ] 1: old"),
                    "2026-12-30": ("😺", "- [ ] 1: wash"),
                },
                "closed 2026-12-30 -> 2026-12-31\n",
                {
                    "2026-12-28": ("😺", "- [ ] 1: old"),
                    "2026-12-30": ("⭐️",),
                    "2026-12-31": ("😺", "- [ ] 1: wash"),
                },
            ),
            "one day left open": (
                "2026-12-30",
                {"2026-12-28": ("😺", "- [ ] 1: wash")},
                "closed 2026-12-28 -> 2026-12-30\n",
                {"2026-12-28": ("⭐️",), "2026-12-30": ("😺", "- [ ] 1: wash")},
            ),
            "several days left open": (
                "2026-12-30",
                {
                    "2026-12-24": ("😺", "- [x] 1: fed"),
                    "2026-12-28": ("😺", "- [x] 1: done", "- [ ] 2: wash"),
                    "2026-12-29": ("😺", "- [ ] 1: wash", "- [ ] 2: walk"),
                    "2026-12-31": ("😺", "- [ ] 1: later"),
                },
                (
                    "closed 2026-12-24\n"
                    "closed 2026-12-28 -> 2026-12-30\n"
                    "closed 2026-12-29 -> 2026-12-30\n"
                ),
                {
                    "2026-12-24": ("⭐️", "- [x] 1: fed"),
                    "2026-12-28": ("⭐️", "- [x] 1: done"),
                    "2026-12-29": ("⭐️",),
                    "2026-12-30": ("😺", "- [ ] 2: wash", "- [ ] 3: walk"),
                    "2026-12-31": ("😺", "- [ ] 1: later"),
                },
            ),
            "today closed": (
                "2026-12-30",
                {
                    "2026-12-28": ("😺", "- [ ] 1: wash"),
                    "2026-12-30": ("⭐️", "- [x] 1: done"),
                },
                "closed 2026-12-28 -> 2026-12-31\n",
                {
                    "2026-12-28": ("⭐️",),
                    "2026-12-30": ("⭐️", "- [x] 1: done"),
                    "2026-12-31": ("😺", "- [ ] 1: wash"),
                },
            ),
            "today not a working day": (
                "2026-12-27",
                {
                    "2026-12-23": ("😺", "- [ ] 1: wash"),
                    "2026-12-24": ("😺", "- [ ] 2: walk"),
                },
                "closed 2026-12-23 -> 2026-12-28\nclosed 2026-12-24 -> 2026-12-28\n",
                {
                    "2026-12-23": ("⭐️",),
                    "2026-12-24": ("⭐️",),
                    "2026-12-28": ("😺", "- [ ] 1: wash", "- [ ] 2: walk"),
                },
            ),
        }
        for number, (name, case) in enumerate(cases.items()):
            today, before, output, after = case
            with self.subTest(name):
                stream = self.tmp / f"demo-{number}"
                for day, (icon, *tasks) in before.items():
                    self.write_day(stream, day, icon, *tasks)
                result = self.run_on(today, "close-day.py", "--context", str(stream))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, output)
                found = {}
                for path in stream.iterdir():
                    headline = path.read_text(encoding="utf-8").splitlines()[0]
                    found[path.stem] = (headline.split()[-1], *self.task_lines(path))
                self.assertEqual(found, after)

    def test_close_day_without_a_day_to_close_changes_nothing(self) -> None:
        cases = {
            "later": (
                {"2026-12-30": "⭐️", "2026-12-31": "😺", "2027-01-04": "😺"},
                "later has no open day until 2026-12-31; pass --day to close it\n",
            ),
            "closed": ({"2026-12-30": "⭐️"}, "closed has no open day\n"),
            "empty": ({}, "empty has no open day\n"),
        }
        for name, (days, message) in cases.items():
            with self.subTest(name):
                stream = self.tmp / name
                stream.mkdir()
                for day, icon in days.items():
                    self.write_day(stream, day, icon, "- [ ] 1: wash")
                before = self.stream_files(stream)
                result = self.run_on(
                    "2026-12-30", "close-day.py", "--context", str(stream)
                )
                self.assertEqual(result.returncode, 1)
                self.assertEqual((result.stdout, result.stderr), ("", message))
                self.assertEqual(self.stream_files(stream), before)

    def test_close_day_moves_several_days_to_the_chosen_day(self) -> None:
        stream = self.tmp / "demo"
        self.write_day(stream, "2026-12-28", "😺", "- [ ] 1: wash")
        self.write_day(stream, "2026-12-29", "😺", "- [ ] 2: walk")
        result = self.run_on(
            "2026-12-30", "close-day.py", "--context", str(stream), "--to", "2027-01-04"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            "closed 2026-12-28 -> 2027-01-04\nclosed 2026-12-29 -> 2027-01-04\n",
        )
        self.assertEqual(
            self.task_lines(stream / "2027-01-04.md"),
            ["- [ ] 1: wash", "- [ ] 2: walk"],
        )
        self.assertFalse((stream / "2026-12-30.md").exists())

    def test_close_day_that_is_refused_changes_no_file(self) -> None:
        stream = self.tmp / "demo"
        self.write_day(stream, "2026-12-28", "😺", "- [ ] 1: wash")
        self.write_day(stream, "2026-12-29", "😺", "- [ ] 2: walk")
        self.write_day(stream, "2026-12-31", "⭐️", "- [x] 1: done")
        before = self.stream_files(stream)
        same_day = "cannot move tasks to 2026-12-29, because that day closes"
        for args, message in (
            (("--to", "2026-12-29"), same_day),
            (("--day", "2026-12-29", "--to", "2026-12-29"), same_day),
            (("--to", "2026-12-31"), "is already closed"),
            (("--to", "2027-01-02"), "2027-01-02 is not a working day"),
        ):
            with self.subTest(args=args):
                result = self.run_on(
                    "2026-12-30", "close-day.py", "--context", str(stream), *args
                )
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr)
                self.assertEqual(self.stream_files(stream), before)

    def test_unreadable_older_day_stops_only_a_late_close(self) -> None:
        stream = self.tmp / "demo"
        self.write_day(stream, "2026-12-28", "😺", "- [ ] 1: wash")
        self.write_day(stream, "2026-12-29", "😺", "not a checkbox")
        before = self.stream_files(stream)
        late = self.run_on("2026-12-30", "close-day.py", "--context", str(stream))
        self.assertEqual(late.returncode, 1)
        self.assertIn("2026-12-29.md:3 is not a checkbox", late.stderr)
        self.assertEqual(self.stream_files(stream), before)
        self.write_day(stream, "2026-12-30", "😺", "- [ ] 1: walk")
        closed = self.run_on("2026-12-30", "close-day.py", "--context", str(stream))
        self.assertEqual(closed.stdout, "closed 2026-12-30 -> 2026-12-31\n")

    def test_close_several_days_names_the_corrected_indents_last(self) -> None:
        stream = self.tmp / "demo"
        for day, first, second in (
            ("2026-12-28", 1, 2),
            ("2026-12-29", 3, 4),
            ("2026-12-30", 5, 6),
        ):
            tasks = (f"  - [ ] {first}: t{first}", f"- [ ] {second}: t{second}")
            self.write_day(stream, day, "😺", *tasks)
        result = self.run_on(
            "2026-12-31", "close-day.py", "--context", str(stream), "--to", "2027-01-04"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "closed 2026-12-28 -> 2027-01-04",
                "closed 2026-12-29 -> 2027-01-04",
                "closed 2026-12-30 -> 2027-01-04",
                *(
                    f'the indent of task {number} matched no level: "t{number}" '
                    "is now a top-level task"
                    for number in (2, 4, 6)
                ),
            ],
        )

    def test_searches_skip_hidden_directories_and_node_modules(self) -> None:
        for parent in (".claude/worktrees/copy", "node_modules/pkg", "work"):
            self.write_day(
                self.tmp / parent / "demo", "2026-12-18", "😺", "- [ ] wash the hippo"
            )
        self.write_day(
            self.tmp / "work" / "future-activities", "2026-12-18", "😺", "- [ ] x"
        )
        for start in (self.tmp, self.tmp / ".claude" / "worktrees" / "copy"):
            with self.subTest(start=start):
                listed = self.run_plugin("find-open-days.py", cwd=start)
                self.assertEqual(listed.returncode, 0, listed.stderr)
                self.assertEqual(listed.stdout, "demo 2026-12-18\n")

        by_slug = self.run_plugin(
            "postpone-task.py", "--context", "demo", "--text", "later", cwd=self.tmp
        )
        self.assertEqual(by_slug.returncode, 0, by_slug.stderr)
        self.assertTrue((self.tmp / "work/demo/future-activities/later.md").is_file())

        by_path = self.run_plugin(
            "postpone-task.py",
            "--context",
            "node_modules/pkg/demo",
            "--text",
            "later",
            cwd=self.tmp,
        )
        self.assertEqual(by_path.returncode, 0, by_path.stderr)

    def test_slug_search_works_from_inside_a_hidden_directory(self) -> None:
        start = self.tmp / ".claude" / "worktrees" / "copy"
        self.write_day(start / "work" / "demo", "2026-12-18", "😺", "- [ ] x")
        result = self.run_plugin(
            "postpone-task.py", "--context", "demo", "--text", "later", cwd=start
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_find_open_days_lists_a_symlinked_stream(self) -> None:
        elsewhere = Path(tempfile.mkdtemp())
        try:
            self.write_day(elsewhere / "demo", "2026-12-18", "😺", "- [ ] x")
            (self.tmp / "link").symlink_to(elsewhere / "demo")
            listed = self.run_plugin("find-open-days.py", cwd=self.tmp)
            self.assertEqual(listed.stdout, "demo 2026-12-18\n", listed.stderr)
        finally:
            shutil.rmtree(elsewhere)

    def test_help_shows_the_script_file_name(self) -> None:
        env = isolated_env(self.home, {"PYTHON_COLORS": "0"})
        for script in (
            "add-in.py",
            "add-out.py",
            "add-task.py",
            "check-task.py",
            "close-day.py",
            "find-open-days.py",
            "merge-days.py",
            "move-task.py",
            "postpone-task.py",
            "setup-cat-tracker.py",
            "show-tasks.py",
            "start-tracker.py",
        ):
            with self.subTest(script=script):
                result = self.run_plugin(script, "--help", env=env)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(
                    result.stdout.startswith(f"usage: {script} "), result.stdout
                )

    def test_help_shows_the_options_of_a_task(self) -> None:
        env = isolated_env(self.home, {"PYTHON_COLORS": "0"})
        for script in ("add-task.py", "start-tracker.py"):
            result = self.run_plugin(script, "--help", env=env)
            for option in ("--text TEXT", "--in FILE", "--out FILE", "--done"):
                with self.subTest(script=script, option=option):
                    self.assertIn(f"\n  {option}", result.stdout)

    def test_text_joined_to_its_option_is_refused(self) -> None:
        workday = self.open_day("- [ ] 1: wash the hippo")
        before = workday.read_text(encoding="utf-8")
        result = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--text=walk the goldfish",
            "--text",
            "call Gertie",
            env=self.env,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--text", result.stderr)
        self.assertEqual(workday.read_text(encoding="utf-8"), before)

    def start_stream(self, stream: Path | str, cwd: Path | None = None):
        result = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "x",
            cwd=cwd,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def git(self, repo: Path, *args: str) -> str:
        env = {k: v for k, v in self.env.items() if not k.startswith("GIT_")}
        env["XDG_CONFIG_HOME"] = str(self.home / "xdg")
        env["GIT_CONFIG_NOSYSTEM"] = "1"
        return subprocess.run(
            ["git", *args],
            cwd=repo,
            env=env,
            text=True,
            capture_output=True,
            check=True,
        ).stdout

    def test_new_stream_in_a_git_repository_is_ignored(self) -> None:
        self.git(self.tmp, "init", "-q")
        result = self.start_stream("demo", cwd=self.tmp)
        stream = (self.tmp / "demo").resolve()
        self.assertEqual((stream / ".gitignore").read_bytes(), b"*\n")
        self.assertEqual(self.git(self.tmp, "status", "--porcelain"), "")
        self.assertEqual(
            result.stdout,
            f"{stream / '2026-12-18.md'}\nignored by git: {stream / '.gitignore'}\n",
        )

    def test_new_stream_outside_git_gets_gitignore(self) -> None:
        stream = self.tmp / "plain"
        self.start_stream(stream)
        self.assertEqual((stream / ".gitignore").read_bytes(), b"*\n")

    def test_new_nested_stream_ignores_only_the_stream_directory(self) -> None:
        self.start_stream("streams/nuovo", cwd=self.tmp)
        self.assertEqual(
            list(self.tmp.rglob(".gitignore")),
            [self.tmp / "streams" / "nuovo" / ".gitignore"],
        )

    def test_start_tracker_leaves_existing_directory_without_gitignore(self) -> None:
        stream = self.tmp / "existing"
        stream.mkdir()
        result = self.start_stream(stream)
        self.assertFalse((stream / ".gitignore").exists())
        self.assertEqual(result.stdout, f"{stream.resolve() / '2026-12-18.md'}\n")

    def test_start_tracker_keeps_existing_gitignore(self) -> None:
        stream = self.tmp / "custom"
        stream.mkdir()
        (stream / ".gitignore").write_text("*.log\n", encoding="utf-8")
        result = self.start_stream(stream)
        self.assertEqual((stream / ".gitignore").read_text(encoding="utf-8"), "*.log\n")
        self.assertNotIn("ignored by git:", result.stdout)

    def test_close_day_and_postpone_do_not_recreate_gitignore(self) -> None:
        stream = self.tmp / "versioned"
        self.start_stream(stream)
        (stream / ".gitignore").unlink()
        postponed = self.run_plugin(
            "postpone-task.py", "--context", str(stream), "--text", "later"
        )
        self.assertEqual(postponed.returncode, 0, postponed.stderr)
        closed = self.run_plugin(
            "close-day.py", "--context", str(stream), "--day", "2026-12-18"
        )
        self.assertEqual(closed.returncode, 0, closed.stderr)
        self.assertEqual(list(stream.rglob(".gitignore")), [])

    def test_project_setup_writes_no_gitignore(self) -> None:
        for harness in ("claude", "grok", "cursor"):
            result = self.run_plugin(
                "setup-cat-tracker.py", "--project", "--harness", harness
            )
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.cwd.rglob(".gitignore")), [])

    def test_close_day_moves_open_jira_tasks_to_monday(self) -> None:
        stream = self.copy_example("JIRA-910623")
        result = self.run_plugin(
            "close-day.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            env=self.env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        closed = (stream / "2026-12-18.md").read_text(encoding="utf-8")
        dest = (stream / "2026-12-21.md").read_text(encoding="utf-8")
        self.assertIn("JIRA-910623 - 2026-12-18 - ⭐️", closed)
        self.assertNotIn("- [ ]", closed)
        self.assertIn("calcolare la radice quadrata", dest)
        self.assertIn("rivedere il testo", dest)
        again = self.run_plugin(
            "close-day.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            env=self.env,
        )
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertEqual(dest, (stream / "2026-12-21.md").read_text(encoding="utf-8"))

    def test_close_day_matches_write_chapter_examples(self) -> None:
        stream = self.copy_example("write-chapter")
        result = self.run_plugin(
            "close-day.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            env=self.env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        expected_closed = (
            EXAMPLES / "write-chapter" / "dopo-close-day-2026-12-18.md"
        ).read_text(encoding="utf-8")
        expected_dest = (
            EXAMPLES / "write-chapter" / "dopo-close-day-2026-12-21.md"
        ).read_text(encoding="utf-8")
        self.assertEqual(
            (stream / "2026-12-18.md").read_text(encoding="utf-8"), expected_closed
        )
        self.assertEqual(
            (stream / "2026-12-21.md").read_text(encoding="utf-8"), expected_dest
        )

    def test_add_task_matches_design_example(self) -> None:
        stream = self.copy_example("JIRA-910623")
        workday = stream / "2026-12-18.md"
        result = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--text",
            "La discesa dei cavoli in salita",
            "--in",
            "discesa.md",
            "--out",
            "cavoli.md",
            "strada.md",
            env=self.env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        text = workday.read_text(encoding="utf-8")
        self.assertIn(
            "- [ ] 3: La discesa dei cavoli in salita in: `discesa.md` out: `cavoli.md` `strada.md`",
            text,
        )

    def test_start_tracker_from_copies_intent_not_files(self) -> None:
        source = self.copy_example("write-chapter")
        dest = self.tmp / "nuovo-capitolo"
        result = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(dest),
            "--from",
            str(source),
            "--day",
            "2026-12-18",
            env=self.env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        text = (dest / "2026-12-18.md").read_text(encoding="utf-8")
        self.assertIn("- [ ] 1: scrivere il capitolo out: `capitolo.md`", text)
        self.assertIn("- [ ] 2: raccogliere le fonti out: `fonti.md`", text)
        self.assertNotIn("- [x]", text)
        self.assertFalse((dest / "fonti.md").exists())

    def test_find_open_days_and_merge(self) -> None:
        stream = self.tmp / "merge-stream"
        first = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-17",
            "--text",
            "old open",
            env=self.env,
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        self.write_day(stream, "2026-12-18", "😺", "- [ ] today open")
        listed = self.run_plugin(
            "find-open-days.py", "--path", str(self.tmp), env=self.env
        )
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn("merge-stream 2026-12-17 2026-12-18", listed.stdout)
        merged = self.run_plugin(
            "merge-days.py", "--context", str(stream), env=self.env
        )
        self.assertEqual(merged.returncode, 0, merged.stderr)
        open_files = []
        closed_files = []
        for path in sorted(stream.glob("????-??-??.md")):
            text = path.read_text(encoding="utf-8")
            if "😺" in text.splitlines()[0]:
                open_files.append(text)
            else:
                closed_files.append(text)
        self.assertEqual(len(open_files), 1)
        self.assertIn("- [ ] 1: today open", open_files[0])
        self.assertIn("- [ ] 2: old open", open_files[0])
        self.assertTrue(closed_files)
        self.assertTrue(all("old open" not in text for text in closed_files))

    def test_postpone_writes_future_files_and_removes_checkbox(self) -> None:
        stream = self.copy_example("JIRA-910623")
        result = self.run_plugin(
            "postpone-task.py",
            "--context",
            str(stream),
            "--from",
            "2026-12-18",
            "--task",
            "2",
            env=self.env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        workday = (stream / "2026-12-18.md").read_text(encoding="utf-8")
        self.assertNotIn("rivedere il testo", workday)
        index = (stream / "future-activities.md").read_text(encoding="utf-8")
        self.assertIn("rivedere il testo di `bozza.md`", index)
        self.assertTrue(any((stream / "future-activities").glob("*.md")))

    def test_setup_saturday_changes_friday_destination(self) -> None:
        setup = self.run_plugin("setup-cat-tracker.py", "--saturday", env=self.env)
        self.assertEqual(setup.returncode, 0, setup.stderr)
        stream = self.tmp / "sat"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "friday work",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        closed = self.run_plugin(
            "close-day.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            env=self.env,
        )
        self.assertEqual(closed.returncode, 0, closed.stderr)
        self.assertTrue((stream / "2026-12-19.md").is_file())

    def test_close_day_rejects_saturday_destination_by_default(self) -> None:
        stream = self.tmp / "nosat"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "x",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        closed = self.run_plugin(
            "close-day.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--to",
            "2026-12-19",
            env=self.env,
        )
        self.assertNotEqual(closed.returncode, 0)
        self.assertIn("not a working day", closed.stderr)

    def test_project_override_changes_friday_destination(self) -> None:
        project = self.tmp / "project"
        project.mkdir()
        setup = self.run_plugin(
            "setup-cat-tracker.py",
            "--saturday",
            "--sunday",
            "--project",
            "--harness",
            "claude",
            cwd=project,
            env=self.env,
        )
        self.assertEqual(setup.returncode, 0, setup.stderr)
        override = project / ".claude" / "cat-tracker-setup.md"
        self.assertTrue(override.is_file())
        self.assertFalse((ROOT / ".claude" / "cat-tracker-setup.md").exists())
        stream = project / "demo"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            "demo",
            "--day",
            "2026-12-18",
            "--text",
            "friday work",
            cwd=project,
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        self.assertTrue((stream / "2026-12-18.md").is_file())
        closed = self.run_plugin(
            "close-day.py",
            "--context",
            "demo",
            "--day",
            "2026-12-18",
            cwd=project,
            env=self.env,
        )
        self.assertEqual(closed.returncode, 0, closed.stderr)
        self.assertIn("2026-12-19", closed.stdout)
        self.assertTrue((stream / "2026-12-19.md").is_file())
        self.assertFalse((stream / "2026-12-21.md").exists())

    def test_setup_show_names_default_source(self) -> None:
        empty = self.tmp / "empty-setup"
        empty.mkdir()
        shown = self.run_plugin(
            "setup-cat-tracker.py", "--show", cwd=empty, env=self.env
        )
        self.assertEqual(shown.returncode, 0, shown.stderr)
        self.assertIn("monday tuesday wednesday thursday friday", shown.stdout)
        self.assertIn("source: default", shown.stdout)

    def test_setup_show_names_project_file(self) -> None:
        project = self.tmp / "show-project"
        project.mkdir()
        written = self.run_plugin(
            "setup-cat-tracker.py",
            "--saturday",
            "--project",
            "--harness",
            "claude",
            cwd=project,
            env=self.env,
        )
        self.assertEqual(written.returncode, 0, written.stderr)
        shown = self.run_plugin(
            "setup-cat-tracker.py", "--show", cwd=project, env=self.env
        )
        self.assertEqual(shown.returncode, 0, shown.stderr)
        override = (project / ".claude" / "cat-tracker-setup.md").resolve()
        self.assertIn("saturday", shown.stdout)
        self.assertIn(f"source: {override}", shown.stdout)

    def test_user_setup_warns_when_project_override_wins(self) -> None:
        project = self.tmp / "warn-project"
        project.mkdir()
        override = self.run_plugin(
            "setup-cat-tracker.py",
            "--saturday",
            "--sunday",
            "--project",
            "--harness",
            "claude",
            cwd=project,
            env=self.env,
        )
        self.assertEqual(override.returncode, 0, override.stderr)
        written = self.run_plugin(
            "setup-cat-tracker.py",
            "--harness",
            "claude",
            cwd=project,
            env=self.env,
        )
        self.assertEqual(written.returncode, 0, written.stderr)
        user_file = Path(self.env["CLAUDE_CONFIG_DIR"]) / "cat-tracker-setup.md"
        self.assertTrue(user_file.is_file())
        self.assertEqual(
            user_file.read_text(encoding="utf-8"),
            "monday\ntuesday\nwednesday\nthursday\nfriday\n",
        )
        project_file = (project / ".claude" / "cat-tracker-setup.md").resolve()
        self.assertIn("warning: project override still wins:", written.stdout)
        self.assertIn(str(project_file), written.stdout)
        shown = self.run_plugin(
            "setup-cat-tracker.py", "--show", cwd=project, env=self.env
        )
        self.assertEqual(shown.returncode, 0, shown.stderr)
        self.assertIn("saturday sunday", shown.stdout)
        self.assertIn(f"source: {project_file}", shown.stdout)

    def test_setup_skill_asks_where_to_write(self) -> None:
        text = (ROOT / "skills" / "setup-cat-tracker" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("Ask where to write", text)
        self.assertIn("source:", text)
        self.assertIn("warning: project override still wins", text)

    def test_check_task_prints_number_and_text(self) -> None:
        stream = self.copy_example("JIRA-910623")
        workday = stream / "2026-12-18.md"
        checked = self.run_plugin(
            "check-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            env=self.env,
        )
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertIn("checked task 1:", checked.stdout)
        self.assertIn("calcolare la radice quadrata", checked.stdout)

    def test_add_task_parent_keeps_numbers_and_check_task_prints_text(self) -> None:
        stream = self.tmp / "shift"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "parent work",
            "--text",
            "later work",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-18.md"
        added = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--parent",
            "1",
            "--text",
            "build first",
            env=self.env,
        )
        self.assertEqual(added.returncode, 0, added.stderr)
        checked = self.run_plugin(
            "check-task.py",
            "--workday",
            str(workday),
            "--task",
            "2",
            env=self.env,
        )
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertIn("checked task 2: later work", checked.stdout)
        text = workday.read_text(encoding="utf-8")
        self.assertIn("- [x] 2: later work", text)
        self.assertIn("- [ ] 3: build first", text)

    def test_skills_point_to_ct_mode(self) -> None:
        skills = {path.parent.name: path for path in SKILLS.glob("*/SKILL.md")}
        self.assertIn("ct-mode", skills)
        for name, path in skills.items():
            if name == "ct-mode":
                continue
            with self.subTest(skill=name):
                self.assertIn("../ct-mode/SKILL.md", path.read_text(encoding="utf-8"))

    def test_workday_format_exists_only_in_ct_mode(self) -> None:
        self.assertEqual(
            list(SKILLS.rglob("workday-format.md")),
            [SKILLS / "ct-mode" / "references" / "workday-format.md"],
        )

    def test_scripts_named_in_skills_exist(self) -> None:
        for path in SKILLS.rglob("*.md"):
            text = path.read_text(encoding="utf-8")
            names = re.findall(r"<scripts>/([\w.-]+)|\b([\w-]+\.py)\b", text)
            for name in {first or second for first, second in names}:
                with self.subTest(file=str(path.relative_to(SKILLS)), script=name):
                    self.assertTrue((SCRIPTS / name).is_file())

    def test_links_between_texts_lead_somewhere(self) -> None:
        for path in [
            ROOT / "README.md",
            ROOT / "AGENTS.md",
            *DOCS.rglob("*.md"),
            *SKILLS.rglob("*.md"),
        ]:
            for link in re.findall(
                r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")
            ):
                if "://" in link:
                    continue
                name, _, anchor = link.partition("#")
                target = (path.parent / name).resolve() if name else path
                with self.subTest(file=str(path.relative_to(ROOT)), link=link):
                    self.assertTrue(target.is_file(), "the linked file does not exist")
                    if anchor:
                        self.assertIn(
                            anchor, heading_anchors(target), "no heading has this name"
                        )

    def test_agent_instructions_in_docs_are_the_ones_scripts_write(self) -> None:
        self.start_stream(self.tmp / "demo")
        written = (self.tmp / "demo" / "2026-12-18.md").read_text(encoding="utf-8")
        heading = "## Agent instructions\n"
        expected = heading + written.split(heading)[1]
        copies = 0
        for path in [*DOCS.glob("*.md"), *SKILLS.rglob("*.md")]:
            for block in re.findall(
                r"^```markdown\n(.*?)^```$",
                path.read_text(encoding="utf-8"),
                re.MULTILINE | re.DOTALL,
            ):
                if heading not in block:
                    continue
                copies += 1
                with self.subTest(file=str(path.relative_to(ROOT))):
                    self.assertEqual(
                        block[block.index(heading) :],
                        expected,
                        "copy the text of REMINDER in scripts/cat_tracker/workday.py",
                    )
        self.assertGreater(copies, 0)

    def test_examples_are_in_the_state_before_close_day(self) -> None:
        for name in ("JIRA-910623", "write-chapter"):
            with self.subTest(stream=name):
                days = sorted(EXAMPLES.joinpath(name).glob("????-??-??.md"))
                self.assertEqual(
                    [day.name for day in days],
                    ["2026-12-18.md"],
                    "the examples are not streams in use: "
                    "run the scripts on a copy, and restore tests/examples with git",
                )
                headline = days[0].read_text(encoding="utf-8").splitlines()[0]
                self.assertEqual(headline, f"{name} - 2026-12-18 - 😺")

    def test_add_task_at_inserts_among_siblings(self) -> None:
        stream = self.tmp / "insert"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "first",
            "--text",
            "third",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-18.md"
        inserted = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--text",
            "second",
            "--at",
            "2",
            env=self.env,
        )
        self.assertEqual(inserted.returncode, 0, inserted.stderr)
        lines = [
            line
            for line in workday.read_text(encoding="utf-8").splitlines()
            if line.startswith("- [")
        ]
        self.assertEqual(lines, ["- [ ] 1: first", "- [ ] 3: second", "- [ ] 2: third"])

    def test_add_task_at_inserts_under_parent(self) -> None:
        stream = self.tmp / "tree"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-19",
            "--text",
            "launch later",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-19.md"
        parented = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--parent",
            "1",
            "--text",
            "launch",
            env=self.env,
        )
        self.assertEqual(parented.returncode, 0, parented.stderr)
        inserted = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--parent",
            "1",
            "--text",
            "build",
            "--text",
            "burn cd",
            "--at",
            "1",
            env=self.env,
        )
        self.assertEqual(inserted.returncode, 0, inserted.stderr)
        text = workday.read_text(encoding="utf-8")
        self.assertIn(
            "- [ ] 1: launch later\n  - [ ] 3: build\n  - [ ] 4: burn cd\n  - [ ] 2: launch\n",
            text,
        )

    def test_add_task_without_at_still_appends(self) -> None:
        stream = self.copy_example("JIRA-910623")
        workday = stream / "2026-12-18.md"
        result = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--text",
            "tail task",
            env=self.env,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = [
            line
            for line in workday.read_text(encoding="utf-8").splitlines()
            if line.startswith("- [")
        ]
        self.assertTrue(lines[-1].startswith("- [ ] 3: tail task"))

    def test_add_task_at_out_of_range_leaves_file(self) -> None:
        stream = self.copy_example("JIRA-910623")
        workday = stream / "2026-12-18.md"
        before = workday.read_text(encoding="utf-8")
        result = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--text",
            "nope",
            "--at",
            "9",
            env=self.env,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(workday.read_text(encoding="utf-8"), before)

    def test_move_task_reorders_top_level(self) -> None:
        stream = self.tmp / "reorder"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "first",
            "--text",
            "second",
            "--text",
            "third",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-18.md"
        moved = self.run_plugin(
            "move-task.py",
            "--workday",
            str(workday),
            "--task",
            "3",
            "--at",
            "1",
            env=self.env,
        )
        self.assertEqual(moved.returncode, 0, moved.stderr)
        self.assertIn("moved task 3: third", moved.stdout)
        lines = [
            line
            for line in workday.read_text(encoding="utf-8").splitlines()
            if line.startswith("- [")
        ]
        self.assertEqual(lines, ["- [ ] 3: third", "- [ ] 1: first", "- [ ] 2: second"])

    def test_move_task_inserts_under_parent(self) -> None:
        stream = self.tmp / "reparent"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-19",
            "--text",
            "launch later",
            "--text",
            "build",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-19.md"
        moved = self.run_plugin(
            "move-task.py",
            "--workday",
            str(workday),
            "--task",
            "2",
            "--parent",
            "1",
            "--at",
            "1",
            env=self.env,
        )
        self.assertEqual(moved.returncode, 0, moved.stderr)
        text = workday.read_text(encoding="utf-8")
        self.assertIn("- [ ] 1: launch later\n  - [ ] 2: build\n", text)
        self.assertNotIn("- [ ] 2: build\n- [ ]", text)

    def test_move_task_keeps_children_with_parent(self) -> None:
        stream = self.tmp / "subtree"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "write chapter",
            "--text",
            "review",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-18.md"
        child = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--parent",
            "1",
            "--text",
            "collect sources",
            env=self.env,
        )
        self.assertEqual(child.returncode, 0, child.stderr)
        moved = self.run_plugin(
            "move-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            "--at",
            "2",
            env=self.env,
        )
        self.assertEqual(moved.returncode, 0, moved.stderr)
        text = workday.read_text(encoding="utf-8")
        self.assertIn(
            "- [ ] 2: review\n- [ ] 1: write chapter\n  - [ ] 3: collect sources\n",
            text,
        )

    def test_move_task_without_at_appends(self) -> None:
        stream = self.tmp / "append-move"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "first",
            "--text",
            "second",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-18.md"
        moved = self.run_plugin(
            "move-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            env=self.env,
        )
        self.assertEqual(moved.returncode, 0, moved.stderr)
        lines = [
            line
            for line in workday.read_text(encoding="utf-8").splitlines()
            if line.startswith("- [")
        ]
        self.assertEqual(lines, ["- [ ] 2: second", "- [ ] 1: first"])

    def test_move_task_out_of_range_leaves_file(self) -> None:
        stream = self.copy_example("JIRA-910623")
        workday = stream / "2026-12-18.md"
        before = workday.read_text(encoding="utf-8")
        result = self.run_plugin(
            "move-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            "--at",
            "9",
            env=self.env,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(workday.read_text(encoding="utf-8"), before)

    def test_move_task_refuses_move_under_own_child(self) -> None:
        stream = self.tmp / "cycle"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "parent",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-18.md"
        child = self.run_plugin(
            "add-task.py",
            "--workday",
            str(workday),
            "--parent",
            "1",
            "--text",
            "child",
            env=self.env,
        )
        self.assertEqual(child.returncode, 0, child.stderr)
        before = workday.read_text(encoding="utf-8")
        result = self.run_plugin(
            "move-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            "--parent",
            "2",
            env=self.env,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(workday.read_text(encoding="utf-8"), before)

    def test_compact_and_comma_in_lists_keep_the_same_paths(self) -> None:
        stream = self.tmp / "lists"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-18",
            "--text",
            "hold",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        workday = stream / "2026-12-18.md"
        compact = workday.read_text(encoding="utf-8").replace(
            "- [ ] 1: hold",
            "- [ ] 1: hold in:`a.md`,`quack.mp3`,`quake_for_real_dude.exe`",
        )
        workday.write_text(compact, encoding="utf-8")
        checked = self.run_plugin(
            "check-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            env=self.env,
        )
        self.assertEqual(checked.returncode, 0, checked.stderr)
        after_compact = workday.read_text(encoding="utf-8")
        self.assertIn(
            "- [x] 1: hold in: `a.md` `quack.mp3` `quake_for_real_dude.exe`",
            after_compact,
        )

        spaced = after_compact.replace(
            "- [x] 1: hold in: `a.md` `quack.mp3` `quake_for_real_dude.exe`",
            "- [ ] 1: hold in: `a.md`, `quack.mp3`, `quake_for_real_dude.exe`.",
        )
        workday.write_text(spaced, encoding="utf-8")
        checked_again = self.run_plugin(
            "check-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            env=self.env,
        )
        self.assertEqual(checked_again.returncode, 0, checked_again.stderr)
        self.assertIn(
            "- [x] 1: hold in: `a.md` `quack.mp3` `quake_for_real_dude.exe`",
            workday.read_text(encoding="utf-8"),
        )

    def test_task_text_survives_a_change(self) -> None:
        cases = (
            (
                "controllare in: quale ordine vanno le MR",
                "controllare in: quale ordine vanno le MR",
                "",
            ),
            (
                "controllare in: `a.md` quale ordine",
                "controllare in: `a.md` quale ordine",
                "",
            ),
            (
                "leggere in:`a.md`,`quack.mp3` out: `b.md`.",
                "leggere",
                " in: `a.md` `quack.mp3` out: `b.md`",
            ),
            (
                "capire cosa va out: e perché in: `a.md` out: `b.md` ",
                "capire cosa va out: e perché",
                " in: `a.md` out: `b.md`",
            ),
            (
                "controllare in: `a.md` quale ordine in: `b.md`",
                "controllare in: `a.md` quale ordine",
                " in: `b.md`",
            ),
            (
                "leggere in: `a.md`; `quack.mp3`.,out: `b.md`",
                "leggere",
                " in: `a.md` `quack.mp3` out: `b.md`",
            ),
            ("cercare begin: `a.md`", "cercare begin: `a.md`", ""),
        )
        for row, text, files in cases:
            with self.subTest(row=row):
                workday = self.open_day(f"- [ ] 1: {row}", "- [ ] 2: lavare")
                checked = self.on_day("check-task.py", workday, "--task", "1")
                self.assertEqual(checked.returncode, 0, checked.stderr)
                self.assertEqual(
                    checked.stdout.splitlines()[0], f"checked task 1: {text}"
                )
                self.assertEqual(
                    self.task_lines(workday),
                    [f"- [x] 1: {text}{files}", "- [ ] 2: lavare"],
                )
                again = self.on_day("check-task.py", workday, "--task", "1", "--reopen")
                self.assertEqual(again.returncode, 0, again.stderr)
                self.assertEqual(
                    self.task_lines(workday),
                    [f"- [ ] 1: {text}{files}", "- [ ] 2: lavare"],
                )

    def test_unreadable_task_line_leaves_file(self) -> None:
        for row, error in (
            ("leggere out: `b.md` in: `a.md` ", "out: must follow in:\n"),
            ("in: `a.md`", "task text is empty\n"),
        ):
            with self.subTest(row=row):
                workday = self.open_day(f"- [ ] 1: {row}")
                before = workday.read_bytes()
                result = self.on_day("check-task.py", workday, "--task", "1")
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stderr, error)
                self.assertEqual(workday.read_bytes(), before)

    def test_new_task_that_no_script_can_read_is_refused(self) -> None:
        workday = self.open_day("- [ ] 1: old")
        before = workday.read_bytes()
        stream = self.tmp / "never"
        for args, error in (
            (("--text", ""), "task text is empty\n"),
            (("--text", "ok", "--text", " ", "--in", "a.md"), "task text is empty\n"),
            (("--text", "x out: `b.md`", "--in", "a.md"), "out: must follow in:\n"),
        ):
            with self.subTest(args=args):
                added = self.on_day("add-task.py", workday, *args)
                self.assertEqual((added.returncode, added.stderr), (1, error))
                self.assertEqual(workday.read_bytes(), before)
                started = self.run_plugin(
                    "start-tracker.py", "--context", str(stream), *args
                )
                self.assertEqual((started.returncode, started.stderr), (1, error))
                self.assertFalse(stream.exists())

    def test_text_that_starts_with_a_number_is_text(self) -> None:
        workday = self.open_day("- [ ] 48: morto che parla", "- [ ] 50: tondo")
        added = self.on_day("add-task.py", workday, "--text", "3: ippopotami")
        self.assertEqual(added.returncode, 0, added.stderr)
        checked = self.on_day("check-task.py", workday, "--task", "51")
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertEqual(
            checked.stdout.splitlines()[0], "checked task 51: 3: ippopotami"
        )
        self.assertEqual(
            self.task_lines(workday),
            [
                "- [ ] 48: morto che parla",
                "- [ ] 50: tondo",
                "- [x] 51: 3: ippopotami",
            ],
        )

    def test_handwritten_lines_get_a_number(self) -> None:
        boxes = ["- [ ] 48: morto che parla", "- [ ] 50: un numero tondo"]
        for written, expected in (
            ("lavare l'ippopotamo", "51: lavare l'ippopotamo"),
            ("3 ippopotami da lavare", "51: 3 ippopotami da lavare"),
            ("3: ippopotami da lavare", "3: ippopotami da lavare"),
            ("48 morto che canta", "51: 48 morto che canta"),
            ("007 al lavoro", "51: 007 al lavoro"),
            ("10:30 chiamare Gertie", "51: 10:30 chiamare Gertie"),
            ("48: morto che canta", "51: morto che canta"),
            ("  3:  ippopotami da lavare", "3: ippopotami da lavare"),
            ("007: al lavoro", "51: 007: al lavoro"),
            ("٣: ippopotami da lavare", "51: ٣: ippopotami da lavare"),
            ("49: ", "51: 49:"),
        ):
            with self.subTest(written=written):
                workday = self.open_day(*boxes, f"- [ ] {written}")
                shown = self.on_day("show-tasks.py", workday)
                self.assertEqual(shown.returncode, 0, shown.stderr)
                self.assertEqual(
                    self.task_lines(workday), [*boxes, f"- [ ] {expected}"]
                )

        workday = self.open_day(*boxes, "- [ ] 3: ippopotami da lavare")
        checked = self.on_day("check-task.py", workday, "--task", "3")
        self.assertEqual(
            checked.stdout.splitlines()[0], "checked task 3: ippopotami da lavare"
        )

    def test_missing_numbers_follow_the_highest_in_file_order(self) -> None:
        for written, expected in (
            (
                ("48: copia", "48: morto che parla", "50: tondo"),
                ["48: copia", "51: morto che parla", "50: tondo"],
            ),
            (("prima", "48: a", "50: b"), ["51: prima", "48: a", "50: b"]),
            (("prima", "48: a", "ultima"), ["49: prima", "48: a", "50: ultima"]),
        ):
            with self.subTest(written=written):
                workday = self.open_day(*(f"- [ ] {line}" for line in written))
                shown = self.on_day("show-tasks.py", workday)
                self.assertEqual(shown.returncode, 0, shown.stderr)
                self.assertEqual(
                    self.task_lines(workday), [f"- [ ] {line}" for line in expected]
                )

    def test_first_script_numbers_an_open_day_without_numbers(self) -> None:
        for name, args, last in (
            ("show-tasks.py", (), "- [ ] 4: wash the hippo"),
            ("check-task.py", ("--task", "4"), "- [x] 4: wash the hippo"),
        ):
            with self.subTest(script=name):
                workday = self.open_day(
                    "- [ ] publish the merge requests",
                    "  - [x] open the merge requests",
                    "    - [ ] find a reviewer",
                    "- [ ] wash the hippo",
                )
                result = self.on_day(name, workday, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    self.task_lines(workday),
                    [
                        "- [ ] 1: publish the merge requests",
                        "  - [x] 2: open the merge requests",
                        "    - [ ] 3: find a reviewer",
                        last,
                    ],
                )

    def test_new_day_after_closed_days_starts_from_one(self) -> None:
        stream = self.tmp / "demo"
        self.write_day(stream, "2026-12-17", "⭐️", "- [x] 7: old")
        result = self.run_plugin(
            "start-tracker.py", "--context", str(stream), "--text", "a", "--text", "b"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            self.task_lines(stream / "2026-12-18.md"), ["- [ ] 1: a", "- [ ] 2: b"]
        )

    def test_numbers_stay_valid_after_lines_are_cut(self) -> None:
        workday = self.open_day(
            "- [ ] 48: morto che parla", "- [ ] 50: un numero tondo"
        )
        before = workday.read_bytes()
        for name, args in (
            ("check-task.py", ("--task", "49")),
            ("add-task.py", ("--parent", "49", "--text", "x")),
            ("move-task.py", ("--task", "48", "--parent", "49")),
        ):
            with self.subTest(script=name):
                missing = self.on_day(name, workday, *args)
                self.assertEqual(missing.returncode, 1)
                self.assertEqual(missing.stderr, "task 49 is not in the workday\n")
                self.assertEqual(workday.read_bytes(), before)

        checked = self.on_day("check-task.py", workday, "--task", "50")
        self.assertEqual(checked.returncode, 0, checked.stderr)
        added = self.on_day("add-task.py", workday, "--text", "nuovo", "--at", "1")
        self.assertEqual(added.returncode, 0, added.stderr)
        step = self.on_day("add-task.py", workday, "--text", "step", "--parent", "48")
        self.assertEqual(step.returncode, 0, step.stderr)
        self.assertEqual(
            self.task_lines(workday),
            [
                "- [ ] 51: nuovo",
                "- [ ] 48: morto che parla",
                "  - [ ] 52: step",
                "- [x] 50: un numero tondo",
            ],
        )

    def test_numbers_of_tasks_moved_between_days(self) -> None:
        cases = {
            "free number": (
                ("- [ ] 2: uno", "- [x] 5: fatto", "- [ ] 7: due"),
                ("- [ ] 1: oggi",),
                ["- [x] 5: fatto"],
                ["- [ ] 1: oggi", "- [ ] 2: uno", "- [ ] 7: due"],
            ),
            "used number": (
                ("- [ ] 2: 3 ippopotami da lavare", "- [ ] 7: due"),
                ("- [ ] 1: oggi", "- [x] 2: altro"),
                [],
                [
                    "- [ ] 1: oggi",
                    "- [x] 2: altro",
                    "- [ ] 8: 3 ippopotami da lavare",
                    "- [ ] 7: due",
                ],
            ),
            "split task": (
                ("- [ ] 3: capitolo", "  - [x] 4: fonti", "  - [ ] 6: bozza"),
                ("- [ ] 1: oggi",),
                ["- [-] 3: capitolo", "  - [x] 4: fonti"],
                ["- [ ] 1: oggi", "- [ ] 3: capitolo", "  - [ ] 6: bozza"],
            ),
            "same task with another number": (
                ("- [ ] 2: lavare", "  - [ ] 3: asciugare"),
                ("- [ ] 8: lavare", "  - [ ] 9: asciugare"),
                [],
                ["- [ ] 8: lavare", "  - [ ] 9: asciugare"],
            ),
        }
        for script, args in (
            ("close-day.py", ("--day", "2026-12-17")),
            ("merge-days.py", ()),
        ):
            for name, (source, dest, source_after, dest_after) in cases.items():
                with self.subTest(script=script, case=name):
                    stream = self.tmp / script / name
                    source_day = self.write_day(stream, "2026-12-17", "😺", *source)
                    dest_day = self.write_day(stream, "2026-12-18", "😺", *dest)
                    result = self.run_plugin(script, "--context", str(stream), *args)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(self.task_lines(source_day), source_after)
                    self.assertEqual(self.task_lines(dest_day), dest_after)

    def test_start_tracker_from_gives_new_numbers(self) -> None:
        source = self.tmp / "source"
        self.write_day(
            source,
            "2026-12-17",
            "⭐️",
            "- [-] 4: capitolo",
            "  - [x] 5: fonti",
            "- [x] 2: lavare",
        )
        self.write_day(
            source,
            "2026-12-18",
            "😺",
            "- [ ] 4: capitolo",
            "  - [ ] 9: bozza",
            "- [ ] 10: lavare",
        )
        dest = self.tmp / "dest"
        result = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(dest),
            "--from",
            str(source),
            "--text",
            "nuovo",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            self.task_lines(dest / "2026-12-18.md"),
            [
                "- [ ] 1: capitolo",
                "  - [ ] 2: fonti",
                "- [ ] 3: lavare",
                "- [ ] 4: capitolo",
                "  - [ ] 5: bozza",
                "- [ ] 6: nuovo",
            ],
        )

    def test_postpone_writes_text_without_the_number(self) -> None:
        workday = self.open_day(
            "- [ ] 48: morto che parla", "- [ ] 50: un numero tondo"
        )
        stream = workday.parent
        result = self.run_plugin(
            "postpone-task.py",
            "--context",
            str(stream),
            "--from",
            "2026-12-28",
            "--task",
            "48",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        handoff = stream / "future-activities" / "morto-che-parla.md"
        self.assertEqual(
            handoff.read_text(encoding="utf-8").splitlines()[0], "# morto che parla"
        )
        self.assertEqual(
            self.task_lines(stream / "future-activities.md"),
            [
                "- [ ] morto che parla. see `future-activities/morto-che-parla.md`",
            ],
        )
        self.assertEqual(self.task_lines(workday), ["- [ ] 50: un numero tondo"])

    def test_add_in_and_add_out_add_only_new_files(self) -> None:
        for marker, before, after in (
            ("in", "wash", "wash in: `review.md` `test.md`"),
            (
                "in",
                "wash out: `report.md`",
                "wash in: `review.md` `test.md` out: `report.md`",
            ),
            ("in", "wash in: `test.md`", "wash in: `test.md` `review.md`"),
            (
                "in",
                "wash out: `a.md` out: `b.md`",
                "wash out: `a.md` in: `review.md` `test.md` out: `b.md`",
            ),
            (
                "out",
                "wash in: `a.md` out: `test.md`",
                "wash in: `a.md` out: `test.md` `review.md`",
            ),
        ):
            with self.subTest(marker=marker, before=before):
                workday = self.open_day("- [ ] 1: old", f"- [ ] 3: {before}")
                for _run in range(2):
                    result = self.on_day(
                        f"add-{marker}.py",
                        workday,
                        "--task",
                        "3",
                        f"--{marker}",
                        "review.md",
                        "test.md",
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(
                        result.stdout.splitlines()[0], f"updated {marker}: on task 3"
                    )
                    self.assertEqual(
                        self.task_lines(workday), ["- [ ] 1: old", f"- [ ] 3: {after}"]
                    )

    def test_show_tasks_numbers_an_open_day_once(self) -> None:
        workday = self.open_day(
            "- [ ] publish the merge requests in:`review.md`",
            "  - [x] open the merge requests",
            "    - [ ] find a reviewer",
            "- [ ] wash the hippo",
            "",
            "## Agent instructions",
            "",
            "Old instructions.",
        )
        expected = (
            "demo - 2026-12-28 - 😺\n"
            "- [ ] 1: publish the merge requests in: `review.md`\n"
            "  - [x] 2: open the merge requests\n"
            "    - [ ] 3: find a reviewer\n"
            "- [ ] 4: wash the hippo\n"
        )
        first = self.on_day("show-tasks.py", workday)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(first.stdout, expected)
        self.assertEqual(
            workday.read_text(encoding="utf-8"),
            "demo - 2026-12-28 - 😺\n\n"
            "- [ ] 1: publish the merge requests in: `review.md`\n"
            "  - [x] 2: open the merge requests\n"
            "    - [ ] 3: find a reviewer\n"
            "- [ ] 4: wash the hippo\n"
            "\n## Agent instructions\n\nOld instructions.\n",
        )
        written = workday.stat()
        second = self.on_day("show-tasks.py", workday)
        self.assertEqual(second.stdout, expected)
        again = workday.stat()
        self.assertEqual(
            (again.st_ino, again.st_mtime_ns), (written.st_ino, written.st_mtime_ns)
        )

    def test_show_tasks_never_writes_a_closed_day(self) -> None:
        for boxes, shown in (
            (
                ("- [-] write", "  - [x] collect", "- [x] wash"),
                "- [-] 1: write\n  - [x] 2: collect\n- [x] 3: wash\n",
            ),
            (
                ("- [-] 4: write", "  - [x] 6: collect", "- [x] 5: wash"),
                "- [-] 4: write\n  - [x] 6: collect\n- [x] 5: wash\n",
            ),
        ):
            with self.subTest(boxes=boxes):
                workday = self.write_day(self.tmp / "demo", "2026-12-28", "⭐️", *boxes)
                before = workday.read_bytes()
                result = self.on_day("show-tasks.py", workday)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, f"demo - 2026-12-28 - ⭐️\n{shown}")
                self.assertEqual(workday.read_bytes(), before)

    def test_any_indent_gives_levels_and_becomes_two_spaces(self) -> None:
        top = "is now a top-level task"
        step = 'is now a step of task 1, "t1"'
        for indents, levels, corrected in (
            (("", "    ", "    "), (0, 1, 1), {}),
            (("", "   ", "", "  "), (0, 1, 0, 1), {}),
            (("", "  ", "      ", "  "), (0, 1, 2, 1), {}),
            (("", "\t", "\t\t", "\t"), (0, 1, 2, 1), {}),
            (("", "\t", "", "    "), (0, 1, 0, 1), {}),
            (("", "    ", "\t"), (0, 1, 1), {}),
            (("", "        ", "\t"), (0, 1, 1), {3: step}),
            (("", "    ", "  "), (0, 1, 1), {3: step}),
            (("", "    ", "        ", "  "), (0, 1, 2, 1), {4: step}),
            (
                ("", "  ", "    ", "        ", "      ", "    "),
                (0, 1, 2, 3, 2, 2),
                {5: 'is now a step of task 2, "t2"'},
            ),
            (("  ", "    ", "  "), (0, 1, 0), {}),
            (("  ", "", "  "), (0, 0, 1), {2: top}),
        ):
            with self.subTest(indents=indents):
                workday = self.open_day(
                    *(f"{indent}- [ ] t{n}" for n, indent in enumerate(indents, 1))
                )
                boxes = [
                    f"{'  ' * level}- [ ] {n}: t{n}"
                    for n, level in enumerate(levels, 1)
                ]
                messages = [
                    f'the indent of task {n} matched no level: "t{n}" {result}'
                    for n, result in corrected.items()
                ]
                intro = [*messages, ""] if messages else []
                result = self.on_day("show-tasks.py", workday)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    result.stdout.splitlines(),
                    [*intro, "demo - 2026-12-28 - 😺", *boxes],
                )
                self.assertEqual(self.task_lines(workday), boxes)

    def test_indent_that_matches_no_level_is_corrected_with_a_message(self) -> None:
        workday = self.open_day(
            "- [ ] ciao",
            " - [ ] 2: sono",
            "      - [ ] 3: un castorino",
            "   - [ ] ubriaco",
            "   - [ ] ancora",
        )
        boxes = (
            "- [ ] 4: ciao\n"
            "  - [ ] 2: sono\n"
            "    - [ ] 3: un castorino\n"
            "  - [ ] 5: ubriaco\n"
            "  - [ ] 6: ancora\n"
        )
        first = self.on_day("show-tasks.py", workday)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(
            first.stdout,
            'the indent of task 5 matched no level: "ubriaco" is now a step of '
            f'task 4, "ciao"\n\ndemo - 2026-12-28 - 😺\n{boxes}',
        )
        self.assertIn(f"\n\n{boxes}\n", workday.read_text(encoding="utf-8"))
        second = self.on_day("show-tasks.py", workday)
        self.assertEqual(second.stdout, f"demo - 2026-12-28 - 😺\n{boxes}")

    def test_check_task_makes_the_indent_of_the_file_uniform(self) -> None:
        workday = self.open_day(
            "- [ ] wash the hippo",
            "    - [ ] fill the tub",
            "        - [ ] find the tap",
            "    - [ ] buy soap",
        )
        result = self.on_day("check-task.py", workday, "--task", "3")
        self.assertEqual(result.returncode, 0, result.stderr)
        boxes = [
            "- [ ] 1: wash the hippo",
            "  - [ ] 2: fill the tub",
            "    - [x] 3: find the tap",
            "  - [ ] 4: buy soap",
        ]
        self.assertEqual(
            result.stdout.splitlines(),
            ["checked task 3: find the tap", "", "demo - 2026-12-28 - 😺", *boxes],
        )
        self.assertEqual(self.task_lines(workday), boxes)

    def test_change_names_the_corrected_indent_before_the_boxes(self) -> None:
        workday = self.open_day("- [ ] wash", "    - [ ] fill", "  - [ ] soap")
        result = self.on_day("move-task.py", workday, "--task", "3")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            'the indent of task 3 matched no level: "soap" is now a step of task 1, '
            '"wash"\nmoved task 3: soap\n\ndemo - 2026-12-28 - 😺\n'
            "- [ ] 1: wash\n  - [ ] 2: fill\n- [ ] 3: soap\n",
        )

    def test_scripts_without_boxes_name_the_corrected_indent(self) -> None:
        stream = self.tmp / "demo"
        days = {
            "2026-12-17": ("- [ ] 1: wash", "    - [ ] 2: fill", "  - [ ] 3: soap"),
            "2026-12-18": ("  - [ ] 4: call", "- [ ] 5: walk"),
        }
        first = (
            'the indent of task 3 matched no level: "soap" is now a step of '
            'task 1, "wash"\n'
        )
        second = (
            'the indent of task 5 matched no level: "walk" is now a top-level task\n'
        )
        handoff = stream.resolve() / "future-activities" / "fill.md"
        for name, args, expected in (
            (
                "close-day.py",
                ("--day", "2026-12-17"),
                f"closed 2026-12-17 -> 2026-12-18\n{first}{second}",
            ),
            ("merge-days.py", (), f"merged 2026-12-17 -> 2026-12-18\n{first}{second}"),
            (
                "postpone-task.py",
                ("--from", "2026-12-17", "--task", "2"),
                f"{handoff}\n{first}",
            ),
        ):
            with self.subTest(script=name):
                for day, tasks in days.items():
                    self.write_day(stream, day, "😺", *tasks)
                result = self.run_plugin(name, "--context", str(stream), *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected)

    def test_closed_day_with_any_indent_is_shown_and_not_corrected(self) -> None:
        workday = self.write_day(
            self.tmp / "demo",
            "2026-12-28",
            "⭐️",
            "- [x] wash",
            "    - [x] fill",
            "  - [x] soap",
        )
        before = workday.read_bytes()
        result = self.on_day("show-tasks.py", workday)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            "demo - 2026-12-28 - ⭐️\n- [x] 1: wash\n  - [x] 2: fill\n  - [x] 3: soap\n",
        )
        self.assertEqual(workday.read_bytes(), before)

    def test_changes_print_the_boxes_after_the_change(self) -> None:
        for name, args, message, boxes in (
            (
                "add-task.py",
                ("--text", "walk the goldfish in:`a.md`", "--at", "1"),
                "added 1 task(s)",
                [
                    "- [ ] 4: walk the goldfish in: `a.md`",
                    "- [ ] 1: publish",
                    "  - [x] 2: open the merge requests",
                    "- [ ] 3: wash the hippo",
                ],
            ),
            (
                "add-in.py",
                ("--task", "3", "--in", "a.md"),
                "updated in: on task 3",
                [
                    "- [ ] 1: publish",
                    "  - [x] 2: open the merge requests",
                    "- [ ] 3: wash the hippo in: `a.md`",
                ],
            ),
            (
                "add-out.py",
                ("--task", "1", "--out", "b.md"),
                "updated out: on task 1",
                [
                    "- [ ] 1: publish out: `b.md`",
                    "  - [x] 2: open the merge requests",
                    "- [ ] 3: wash the hippo",
                ],
            ),
            (
                "check-task.py",
                ("--task", "3"),
                "checked task 3: wash the hippo",
                [
                    "- [ ] 1: publish",
                    "  - [x] 2: open the merge requests",
                    "- [x] 3: wash the hippo",
                ],
            ),
            (
                "check-task.py",
                ("--task", "2", "--reopen"),
                "reopened task 2: open the merge requests",
                [
                    "- [ ] 1: publish",
                    "  - [ ] 2: open the merge requests",
                    "- [ ] 3: wash the hippo",
                ],
            ),
            (
                "move-task.py",
                ("--task", "3", "--at", "1"),
                "moved task 3: wash the hippo",
                [
                    "- [ ] 3: wash the hippo",
                    "- [ ] 1: publish",
                    "  - [x] 2: open the merge requests",
                ],
            ),
        ):
            with self.subTest(script=name, args=args):
                workday = self.open_day(
                    "- [ ] publish",
                    "  - [x] open the merge requests",
                    "- [ ] wash the hippo",
                )
                result = self.on_day(name, workday, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                shown = "\n".join(["demo - 2026-12-28 - 😺", *boxes, ""])
                self.assertEqual(result.stdout, f"{message}\n\n{shown}")
                self.assertEqual(self.on_day("show-tasks.py", workday).stdout, shown)

    def test_reopen_changes_only_its_box(self) -> None:
        tree = ("- [x] 1: publish", "  - [x] 2: open", "  - [ ] 3: merge")
        for number, text, expected in (
            ("1", "publish", ["- [ ] 1: publish", "  - [x] 2: open"]),
            ("2", "open", ["- [x] 1: publish", "  - [ ] 2: open"]),
            ("3", "merge", ["- [x] 1: publish", "  - [x] 2: open"]),
        ):
            with self.subTest(task=number):
                workday = self.open_day(*tree)
                result = self.on_day(
                    "check-task.py", workday, "--task", number, "--reopen"
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(
                    result.stdout.splitlines()[0], f"reopened task {number}: {text}"
                )
                self.assertEqual(
                    self.task_lines(workday), [*expected, "  - [ ] 3: merge"]
                )

    def test_reopen_refuses_a_partial_marker(self) -> None:
        workday = self.open_day("- [-] 1: publish", "  - [x] 2: open")
        before = workday.read_bytes()
        result = self.on_day("check-task.py", workday, "--task", "1", "--reopen")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stderr, "cannot reopen a partial tree marker\n")
        self.assertEqual(workday.read_bytes(), before)

    def test_missing_workday_is_an_error_message(self) -> None:
        workday = self.tmp / "demo" / "2026-12-28.md"
        for name, args in (
            ("add-in.py", ("--task", "1", "--in", "a.md")),
            ("add-out.py", ("--task", "1", "--out", "a.md")),
            ("add-task.py", ("--text", "x")),
            ("check-task.py", ("--task", "1")),
            ("move-task.py", ("--task", "1")),
            ("show-tasks.py", ()),
        ):
            with self.subTest(script=name):
                result = self.on_day(name, workday, *args)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stderr, f"missing workday {workday}\n")

    def test_boxes_print_on_a_terminal_without_emoji(self) -> None:
        workday = self.open_day("- [ ] 1: wash the hippo")
        result = self.run_plugin(
            "check-task.py",
            "--workday",
            str(workday),
            "--task",
            "1",
            env={**self.env, "PYTHONIOENCODING": "cp1252"},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            "checked task 1: wash the hippo\n\n"
            "demo - 2026-12-28 - ?\n"
            "- [x] 1: wash the hippo\n",
        )

    def test_new_workday_gets_the_agent_instructions(self) -> None:
        self.start_stream(self.tmp / "demo")
        self.assertEqual(
            (self.tmp / "demo" / "2026-12-18.md").read_text(encoding="utf-8"),
            """demo - 2026-12-18 - 😺

- [ ] 1: x

## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Before you start the task, use the skill `ct:ct-mode`, if it is available.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`.
""",
        )

    def test_postpone_last_task_leaves_open_day_without_checkboxes(self) -> None:
        stream = self.tmp / "empty-open"
        created = self.run_plugin(
            "start-tracker.py",
            "--context",
            str(stream),
            "--day",
            "2026-12-19",
            "--text",
            "only task",
            env=self.env,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        postponed = self.run_plugin(
            "postpone-task.py",
            "--context",
            str(stream),
            "--from",
            "2026-12-19",
            "--task",
            "1",
            env=self.env,
        )
        self.assertEqual(postponed.returncode, 0, postponed.stderr)
        text = (stream / "2026-12-19.md").read_text(encoding="utf-8")
        self.assertIn("😺", text.splitlines()[0])
        self.assertNotIn("- [ ]", text)
        listed = self.run_plugin(
            "find-open-days.py", "--path", str(self.tmp), env=self.env
        )
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn("empty-open", listed.stdout)

    def test_default_runs_ignore_checkout_and_user_setup(self) -> None:
        shown = self.run_plugin("setup-cat-tracker.py", "--show")
        self.assertEqual(shown.returncode, 0, shown.stderr)
        self.assertIn("monday tuesday wednesday thursday friday", shown.stdout)
        self.assertIn("source: default", shown.stdout)

        for relative in (
            Path(".grok/cat-tracker-setup.md"),
            Path(".claude/cat-tracker-setup.md"),
            Path(".cursor/cat-tracker-setup.md"),
        ):
            override = ROOT / relative
            if override.is_file():
                leaked = self.run_plugin("setup-cat-tracker.py", "--show", cwd=ROOT)
                self.assertEqual(leaked.returncode, 0, leaked.stderr)
                self.assertIn(str(override.resolve()), leaked.stdout)
                self.assertNotEqual(shown.stdout, leaked.stdout)
                break

        developer = Path(tempfile.mkdtemp())
        try:
            developer_home = developer / "home"
            developer_home.mkdir()
            user_setup = developer_home / ".cursor" / "cat-tracker-setup.md"
            user_setup.parent.mkdir()
            user_setup.write_text(
                "monday\ntuesday\nwednesday\nthursday\nfriday\nsaturday\nsunday\n",
                encoding="utf-8",
            )
            project = developer / "project"
            project.mkdir()
            project_setup = project / ".cursor" / "cat-tracker-setup.md"
            project_setup.parent.mkdir()
            project_setup.write_text(
                "monday\ntuesday\nwednesday\nthursday\nfriday\nsaturday\nsunday\n",
                encoding="utf-8",
            )
            isolated_show = self.run_plugin("setup-cat-tracker.py", "--show")
            self.assertEqual(isolated_show.returncode, 0, isolated_show.stderr)
            self.assertIn("source: default", isolated_show.stdout)

            leaked_user = self.run_plugin(
                "setup-cat-tracker.py",
                "--show",
                env=isolated_env(developer_home),
            )
            self.assertEqual(leaked_user.returncode, 0, leaked_user.stderr)
            self.assertIn("saturday sunday", leaked_user.stdout)
            self.assertIn(str(user_setup.resolve()), leaked_user.stdout)

            leaked_project = self.run_plugin(
                "setup-cat-tracker.py", "--show", cwd=project
            )
            self.assertEqual(leaked_project.returncode, 0, leaked_project.stderr)
            self.assertIn("saturday sunday", leaked_project.stdout)
            self.assertIn(str(project_setup.resolve()), leaked_project.stdout)

            stream = self.tmp / "isolated-close"
            created = self.run_plugin(
                "start-tracker.py",
                "--context",
                str(stream),
                "--day",
                "2026-12-18",
                "--text",
                "friday work",
            )
            self.assertEqual(created.returncode, 0, created.stderr)
            closed = self.run_plugin(
                "close-day.py",
                "--context",
                str(stream),
                "--day",
                "2026-12-18",
            )
            self.assertEqual(closed.returncode, 0, closed.stderr)
            self.assertTrue((stream / "2026-12-21.md").is_file())
            self.assertFalse((stream / "2026-12-19.md").exists())
        finally:
            shutil.rmtree(developer)


if __name__ == "__main__":
    unittest.main()
