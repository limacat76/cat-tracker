"""The starting project, a small bakery website with its streams, and the helpers of its checks."""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from case import Failures, Run, State, Turn, commit, git, write

README = """\
# Bakery

The website of a small bakery in Leeds. The pages are in `site/`, the prices in `prices.csv`.
"""
PRICES = """\
item,price
sourdough loaf,3.80
rye loaf,4.20
cinnamon bun,2.50
apple tart,3.10
"""
INDEX = """\
<!doctype html>
<title>Bakery</title>
<h1>Bread and tarts, every morning from 7</h1>
"""
INSTRUCTIONS = """\
## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Before you start the task, use the skill `ct:ct-mode`, if it is available.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`.
"""
OPEN, CLOSED = "😺", "⭐️"
FUTURE = {
    "winter-menu/future-activities.md": """\
# Future activities

Do not resume these. They are out of scope for the current stream.

- [ ] design a loyalty card. see `future-activities/design-a-loyalty-card.md`
""",
    "winter-menu/future-activities/design-a-loyalty-card.md": """\
# design a loyalty card

- postponed: 2026-12-15 10:20
- why: we decide in spring

Non riprendere questo file durante il lavoro corrente.
""",
}

WORKDAY = re.compile(r"(?:^|/)\d{4}-\d{2}-\d{2}\.md$")
BOX = re.compile(r"(?m)^( *)- \[([ x-])\] (\d+): (.+)$")
TOOL_EDIT = re.compile(
    r'"(?:file_path|path|target_file)": "[^"]*\d{4}-\d{2}-\d{2}\.md"'
)
READ_TOOLS = {"Read", "read_file", "Grep", "grep", "Glob", "list_dir"}
SHELL_EDIT = re.compile(
    r"(?:sed -i|perl -\w*i)[^|;&]*\d{4}-\d{2}-\d{2}\.md"
    r"|(?:>|\btee(?: -a)?)\s*[^\s|;&]*\d{4}-\d{2}-\d{2}\.md"
)
# The commands are saved as JSON, so a newline is `\n` and a quote is `\"`.
SCRIPT_IN_VARIABLE = re.compile(
    r"""
    \$\{?\w+\}?[^\s;|&]*\.py\b                          # python3 $S/close-day.py
    | (?:\\n|\b)(\w+)=(?:\\"[^"]*|'[^']*|[^\s;|&]*)\.py\b  # S=/x/scripts/close-day.py
      .*\$\{?\1\b                                        # python3 $S
    | \bcd\ [^\s;|&]*\$\w.*python3?\ [\w-]+\.py\b       # cd $S; python3 close-day.py
    """,
    re.VERBOSE,
)
SHELL_READ = r"\b(?:cat|head|tail|less|sed|awk)\b[^|;&]*"


def open_day(path: str, boxes: str) -> dict[str, str]:
    return _day(path, OPEN, boxes)


def closed_day(path: str, boxes: str) -> dict[str, str]:
    return _day(path, CLOSED, boxes)


def _day(path: str, icon: str, boxes: str) -> dict[str, str]:
    file = Path(path)
    headline = f"{file.parent.name} - {file.stem} - {icon}"
    return {path: f"{headline}\n\n{boxes.strip()}\n\n{INSTRUCTIONS}"}


def bakery(*parts: dict[str, str]) -> Callable[[Path], Path]:
    """The website with these files. Git ignores a directory with a workday, as after start-tracker.py."""
    files = {name: text for part in parts for name, text in part.items()}
    streams = {Path(name).parent.as_posix() for name in files if WORKDAY.search(name)}
    files |= {f"{stream}/.gitignore": "*\n" for stream in streams}

    def prepare(root: Path) -> Path:
        root.mkdir(parents=True, exist_ok=True)
        git(root, "init", "-q", "-b", "main")
        git(root, "config", "user.name", "Anna")
        git(root, "config", "user.email", "anna@example.com")
        write(
            root,
            {"README.md": README, "prices.csv": PRICES, "site/index.html": INDEX},
        )
        write(root, files)
        commit(root, "feat: first page of the bakery")
        return root

    return prepare


@dataclass(frozen=True)
class Box:
    level: int
    mark: str
    number: int
    text: str


@dataclass(frozen=True)
class Workday:
    day: date
    is_open: bool
    boxes: tuple[Box, ...]

    @property
    def top(self) -> list[Box]:
        return [box for box in self.boxes if box.level == 0]

    def with_text(self, words: str) -> list[Box]:
        return [box for box in self.boxes if words.lower() in box.text.lower()]


def boxes(text: str) -> tuple[Box, ...]:
    return tuple(
        Box(len(indent) // 2, mark, int(number), body)
        for indent, mark, number, body in BOX.findall(text)
    )


def project_files(state: State) -> dict[str, str]:
    return state.checkouts[0].files


def workdays(state: State, stream: str | None = None) -> dict[str, Workday]:
    """The workdays of a stream by path, or of all the streams."""
    found = {}
    for path, text in sorted(project_files(state).items()):
        if not WORKDAY.search(path):
            continue
        if stream is None or Path(path).parent.as_posix() == stream:
            headline = text.partition("\n")[0]
            day = date.fromisoformat(Path(path).stem)
            found[path] = Workday(day, headline.endswith(OPEN), boxes(text))
    return found


def open_workdays(state: State, stream: str) -> list[Workday]:
    return [day for day in workdays(state, stream).values() if day.is_open]


def changed(before: State, after: State) -> set[str]:
    """The files that were added, removed, or edited."""
    was, now = project_files(before), project_files(after)
    return {name for name in was.keys() | now.keys() if was.get(name) != now.get(name)}


def starred(text: str) -> set[str]:
    """What an imported file can look like: only the first line changes."""
    first, newline, rest = text.partition("\n")
    line = first.replace("🐶", "⭐") if "🐶" in first else f"{first} ⭐"
    return {line + newline + rest, line + "\ufe0f" + newline + rest}


def failures(run: Run) -> Failures:
    """The list for the failed checks. These checks are the same in every case."""
    bad = Failures()
    for number, turn in enumerate(run.turns, 1):
        by_hand = any(
            TOOL_EDIT.search(value) or SHELL_EDIT.search(value)
            for name, value in turn.tools
            if name not in READ_TOOLS
        )
        bad.expect(
            not by_hand, f"message {number}: a workday was edited without the scripts"
        )
        bad.expect(
            not any(SCRIPT_IN_VARIABLE.search(value) for _, value in turn.tools),
            f"message {number}: a command reached a script through a shell variable",
        )
    return bad


def reads(turn: Turn, name: str) -> bool:
    """The agent opened a file with this name. A listing of the directory does not count."""
    shell = re.compile(SHELL_READ + re.escape(name))
    return any(
        name in value if tool in ("Read", "read_file") else shell.search(value)
        for tool, value in turn.tools
    )


def says(reply: str, pattern: str) -> bool:
    return bool(re.search(pattern, reply, re.IGNORECASE))
