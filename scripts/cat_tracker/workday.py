from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .errors import NotAWorkdayError, TrackerError

OPEN_ICON = "😺"
CLOSED_ICON = "⭐️"
CLOSED_ICONS = {"⭐", "⭐️"}
REMINDER = """## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`. If present, read the skill file `references/workday-format.md`.
"""
HEADLINE_RE = re.compile(
    r"^(?P<slug>.+?) - (?P<day>\d{4}-\d{2}-\d{2}) - (?P<icon>\S+)\s*$"
)
TASK_RE = re.compile(r"^(?P<indent> *)- \[(?P<mark>[ x-])\] (?P<body>.+)$")
PATH_RE = re.compile(r"`([^`]+)`")
IN_MARK_RE = re.compile(r"(?:^| )in:\s*")
OUT_MARK_RE = re.compile(r"(?:^| )out:\s*")
WORKDAY_NAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")
MARK_TO_STATUS = {" ": "open", "x": "done", "-": "partial"}
STATUS_TO_MARK = {"open": " ", "done": "x", "partial": "-"}


@dataclass
class Task:
    status: str
    text: str
    ins: list[str] = field(default_factory=list)
    outs: list[str] = field(default_factory=list)
    children: list[Task] = field(default_factory=list)

    def copy(self) -> Task:
        return Task(
            status=self.status,
            text=self.text,
            ins=list(self.ins),
            outs=list(self.outs),
            children=[child.copy() for child in self.children],
        )

    def render_line(self, level: int) -> str:
        line = f"{'  ' * level}- [{STATUS_TO_MARK[self.status]}] {self.text}"
        if self.ins:
            line += " in: " + " ".join(f"`{path}`" for path in self.ins)
        if self.outs:
            line += " out: " + " ".join(f"`{path}`" for path in self.outs)
        return line

    def render_tree(self, level: int = 0) -> list[str]:
        lines = [self.render_line(level)]
        for child in self.children:
            lines.extend(child.render_tree(level + 1))
        return lines

    def walk(self) -> list[Task]:
        found = [self]
        for child in self.children:
            found.extend(child.walk())
        return found


@dataclass
class Workday:
    slug: str
    day: date
    icon: str
    tasks: list[Task]
    reminder: str = REMINDER

    @property
    def open(self) -> bool:
        return self.icon == OPEN_ICON

    def render(self) -> str:
        lines = [f"{self.slug} - {self.day.isoformat()} - {self.icon}", ""]
        for task in self.tasks:
            lines.extend(task.render_tree())
        lines.append("")
        reminder = self.reminder.strip("\n")
        return "\n".join(lines) + "\n" + reminder + "\n"

    def numbered_tasks(self) -> list[Task]:
        numbered: list[Task] = []
        for task in self.tasks:
            numbered.extend(task.walk())
        return numbered


def parse_task_body(body: str) -> tuple[str, list[str], list[str]]:
    in_match = IN_MARK_RE.search(body)
    out_match = OUT_MARK_RE.search(body)
    if in_match is None and out_match is None:
        text = body.strip()
        if not text:
            raise TrackerError("task text is empty")
        return text, [], []
    if (
        in_match is not None
        and out_match is not None
        and out_match.start() < in_match.start()
    ):
        raise TrackerError("out: must follow in:")
    if in_match is None:
        text = body[: out_match.start()].strip()
        outs = PATH_RE.findall(body[out_match.end() :])
        ins: list[str] = []
    elif out_match is None:
        text = body[: in_match.start()].strip()
        ins = PATH_RE.findall(body[in_match.end() :])
        outs = []
    else:
        text = body[: in_match.start()].strip()
        ins = PATH_RE.findall(body[in_match.end() : out_match.start()])
        outs = PATH_RE.findall(body[out_match.end() :])
    if not text:
        raise TrackerError("task text is empty")
    return text, ins, outs


def parse_workday(path: Path) -> Workday:
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    if not lines:
        raise NotAWorkdayError(f"{path} is empty")
    match = HEADLINE_RE.match(lines[0])
    if not match:
        raise NotAWorkdayError(f"{path} has no headline")
    icon = match.group("icon")
    if icon != OPEN_ICON and icon not in CLOSED_ICONS:
        raise TrackerError(f"{path} has unknown headline icon {icon}")
    if icon in CLOSED_ICONS:
        icon = CLOSED_ICON
    tasks: list[Task] = []
    stack: list[tuple[int, Task]] = []
    reminder_at = None
    for index, line in enumerate(lines[1:], start=1):
        if line.startswith("## Agent instructions"):
            reminder_at = index
            break
        if not line.strip():
            continue
        task_match = TASK_RE.match(line)
        if not task_match:
            raise TrackerError(f"{path}:{index + 1} is not a checkbox")
        indent = task_match.group("indent")
        if len(indent) % 2:
            raise TrackerError(f"{path}:{index + 1} indent is not a multiple of 2")
        level = len(indent) // 2
        text, ins, outs = parse_task_body(task_match.group("body"))
        task = Task(
            status=MARK_TO_STATUS[task_match.group("mark")],
            text=text,
            ins=ins,
            outs=outs,
        )
        while stack and stack[-1][0] >= level:
            stack.pop()
        if level == 0:
            tasks.append(task)
        elif not stack or stack[-1][0] != level - 1:
            raise TrackerError(f"{path}:{index + 1} has a broken tree indent")
        else:
            stack[-1][1].children.append(task)
        stack.append((level, task))
    reminder = REMINDER
    if reminder_at is not None:
        reminder = "\n".join(lines[reminder_at:]).strip("\n") + "\n"
    return Workday(
        slug=match.group("slug"),
        day=date.fromisoformat(match.group("day")),
        icon=icon,
        tasks=tasks,
        reminder=reminder,
    )


def write_workday(path: Path, workday: Workday) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(workday.render(), encoding="utf-8")
    tmp.replace(path)


def is_workday_file(path: Path) -> bool:
    return path.is_file() and WORKDAY_NAME_RE.match(path.name) is not None


def list_workdays(stream: Path) -> list[Path]:
    if not stream.is_dir():
        return []
    return sorted(path for path in stream.iterdir() if is_workday_file(path))


def task_by_number(workday: Workday, number: int) -> Task:
    tasks = workday.numbered_tasks()
    if number < 1 or number > len(tasks):
        raise TrackerError(f"task {number} is out of range")
    return tasks[number - 1]


def contains_task(root: Task, target: Task) -> bool:
    return any(node is target for node in root.walk())


def remove_task(workday: Workday, target: Task) -> bool:
    def drop(tasks: list[Task]) -> bool:
        for index, task in enumerate(tasks):
            if task is target:
                del tasks[index]
                return True
            if drop(task.children):
                return True
        return False

    return drop(workday.tasks)


def split_for_close(task: Task) -> tuple[Task | None, Task | None]:
    if not task.children:
        if task.status == "open":
            return None, task.copy()
        return task.copy(), None
    keeps: list[Task] = []
    moves: list[Task] = []
    for child in task.children:
        keep, move = split_for_close(child)
        if keep is not None:
            keeps.append(keep)
        if move is not None:
            moves.append(move)
    if keeps and moves:
        kept = task.copy()
        kept.status = "partial"
        kept.children = keeps
        moved = task.copy()
        moved.status = "open"
        moved.children = moves
        return kept, moved
    if moves:
        moved = task.copy()
        moved.status = "open"
        moved.children = moves
        return None, moved
    kept = task.copy()
    if kept.status == "open":
        kept.status = "done"
    kept.children = keeps
    return kept, None


def rendered_forest(tasks: list[Task]) -> list[str]:
    lines: list[str] = []
    for task in tasks:
        lines.extend(task.render_tree())
    return lines


def already_present(existing: list[Task], incoming: Task) -> bool:
    needle = incoming.render_tree()
    haystack = rendered_forest(existing)
    width = len(needle)
    for start in range(len(haystack) - width + 1):
        if haystack[start : start + width] == needle:
            return True
    return False
