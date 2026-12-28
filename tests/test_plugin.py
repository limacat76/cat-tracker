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

    def task_lines(self, path: Path) -> list[str]:
        lines = path.read_text(encoding="utf-8").splitlines()
        return [line for line in lines if line.lstrip().startswith("- [")]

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
                "- [ ] old",
                "- [x] wash the hippo out: `report.md`",
                "- [ ] walk the goldfish",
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
            ["- [x] wash the hippo", "- [ ] walk the goldfish"],
        )

    def test_add_task_refuses_a_closed_day(self) -> None:
        stream = self.tmp / "JIRA-910623"
        workday = self.write_day(stream, "2026-12-28", "⭐️", "- [x] old")
        before = workday.read_bytes()
        args = ("add-task.py", "--workday", "JIRA-910623/2026-12-28.md", "--text", "x")

        alone = self.run_plugin(*args, cwd=self.tmp)
        self.assertEqual(alone.returncode, 1)
        self.assertEqual(alone.stderr, "JIRA-910623/2026-12-28.md is closed\n")

        self.write_day(stream, "2026-12-29", "😺", "- [ ] new")
        with_open_day = self.run_plugin(*args, cwd=self.tmp)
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
                    self.task_lines(stream / f"{expected}.md"), ["- [ ] x"]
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
                    self.task_lines(stream / f"{expected}.md"), ["- [ ] x"]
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
                self.assertEqual(listed.stdout, "demo\n")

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
            self.assertEqual(listed.stdout, "demo\n", listed.stderr)
        finally:
            shutil.rmtree(elsewhere)

    def test_help_shows_the_script_file_name(self) -> None:
        env = isolated_env(self.home, {"PYTHON_COLORS": "0"})
        for script in (
            "add-out.py",
            "add-task.py",
            "check-task.py",
            "close-day.py",
            "find-open-days.py",
            "merge-days.py",
            "move-task.py",
            "postpone-task.py",
            "setup-cat-tracker.py",
            "start-tracker.py",
        ):
            with self.subTest(script=script):
                result = self.run_plugin(script, "--help", env=env)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(
                    result.stdout.startswith(f"usage: {script} "), result.stdout
                )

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
            "- [ ] La discesa dei cavoli in salita in: `discesa.md` out: `cavoli.md` `strada.md`",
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
        self.assertIn("- [ ] scrivere il capitolo out: `capitolo.md`", text)
        self.assertIn("- [ ] raccogliere le fonti out: `fonti.md`", text)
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
        self.assertIn("- [ ] today open", open_files[0])
        self.assertIn("- [ ] old open", open_files[0])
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

    def test_add_task_parent_shifts_numbers_and_check_task_prints_text(self) -> None:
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
            "3",
            env=self.env,
        )
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertIn("checked task 3: later work", checked.stdout)
        text = workday.read_text(encoding="utf-8")
        self.assertIn("- [x] later work", text)
        self.assertIn("- [ ] build first", text)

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
        self.assertEqual(lines, ["- [ ] first", "- [ ] second", "- [ ] third"])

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
            "- [ ] launch later\n  - [ ] build\n  - [ ] burn cd\n  - [ ] launch\n", text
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
        self.assertTrue(lines[-1].startswith("- [ ] tail task"))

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
        self.assertEqual(lines, ["- [ ] third", "- [ ] first", "- [ ] second"])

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
        self.assertIn("- [ ] launch later\n  - [ ] build\n", text)
        self.assertNotIn("- [ ] build\n- [ ]", text)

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
            "- [ ] review\n- [ ] write chapter\n  - [ ] collect sources\n",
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
        self.assertEqual(lines, ["- [ ] second", "- [ ] first"])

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
            "- [ ] hold",
            "- [ ] hold in:`a.md`,`quack.mp3`,`quake_for_real_dude.exe`",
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
            "- [x] hold in: `a.md` `quack.mp3` `quake_for_real_dude.exe`",
            after_compact,
        )

        spaced = after_compact.replace(
            "- [x] hold in: `a.md` `quack.mp3` `quake_for_real_dude.exe`",
            "- [ ] hold in: `a.md`, `quack.mp3`, `quake_for_real_dude.exe`.",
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
            "- [x] hold in: `a.md` `quack.mp3` `quake_for_real_dude.exe`",
            workday.read_text(encoding="utf-8"),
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
