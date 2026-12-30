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
Before you start the task, use the skill `ct:ct-mode`, if it is available.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`.
"""
HEADLINE_RE = re.compile(
    r"^(?P<slug>.+?) - (?P<day>\d{4}-\d{2}-\d{2}) - (?P<icon>\S+)\s*$"
)
TASK_RE = re.compile(
    r"^(?P<indent>[ \t]*)- \[(?P<mark>[ x-])\] +"
    r"(?:(?P<number>[1-9][0-9]*): (?=.*\S))?(?P<body>.+)$"
)
PATH_RE = re.compile(r"`([^`]+)`")
PATHS = r"\s*`[^`]+`(?:[\s,.;]*`[^`]+`)*[\s,.;]*"
FILES_RE = re.compile(
    rf"(?<!\S)(?:in:(?P<ins>{PATHS}))?(?:(?<![^\s,])out:(?P<outs>{PATHS}))?$"
)
WORKDAY_NAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")
MARK_TO_STATUS = {" ": "open", "x": "done", "-": "partial"}
STATUS_TO_MARK = {"open": " ", "done": "x", "partial": "-"}
TAB_STOP = 4


@dataclass
class Task:
    status: str
    text: str
    ins: list[str] = field(default_factory=list)
    outs: list[str] = field(default_factory=list)
    children: list[Task] = field(default_factory=list)
    number: int | None = None

    def copy(self) -> Task:
        return Task(
            status=self.status,
            text=self.text,
            ins=list(self.ins),
            outs=list(self.outs),
            children=[child.copy() for child in self.children],
            number=self.number,
        )

    def without_numbers(self) -> Task:
        copy = self.copy()
        for task in copy.walk():
            task.number = None
        return copy

    def render_body(self) -> str:
        body = self.text
        if self.ins:
            body += " in: " + " ".join(f"`{path}`" for path in self.ins)
        if self.outs:
            body += " out: " + " ".join(f"`{path}`" for path in self.outs)
        return body

    def render_line(self, level: int) -> str:
        number = "" if self.number is None else f"{self.number}: "
        mark = STATUS_TO_MARK[self.status]
        return f"{'  ' * level}- [{mark}] {number}{self.render_body()}"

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
    indent_messages: list[str] = field(default_factory=list)

    @property
    def open(self) -> bool:
        return self.icon == OPEN_ICON

    @property
    def headline(self) -> str:
        return f"{self.slug} - {self.day.isoformat()} - {self.icon}"

    def render(self) -> str:
        lines = [self.headline, "", *rendered_forest(self.tasks), ""]
        reminder = self.reminder.strip("\n")
        return "\n".join(lines) + "\n" + reminder + "\n"

    def render_boxes(self) -> str:
        return "\n".join([self.headline, *rendered_forest(self.tasks)])

    def numbered_tasks(self) -> list[Task]:
        numbered: list[Task] = []
        for task in self.tasks:
            numbered.extend(task.walk())
        return numbered

    def assign_numbers(self) -> None:
        tasks = self.numbered_tasks()
        highest = max((task.number or 0 for task in tasks), default=0)
        seen: set[int] = set()
        for task in tasks:
            if task.number is None or task.number in seen:
                highest += 1
                task.number = highest
            seen.add(task.number)


@dataclass
class Level:
    """An open level of the tree, while the parser reads the lines below it."""

    task: Task
    width: int
    narrowest: int


def place_task(levels: list[Level], task: Task, width: int) -> bool:
    """Put a task in the open levels. False if its indent matches none of them."""
    if not levels or width > levels[-1].width:
        levels.append(Level(task, width, width))
        return True
    kept = 2 if width > levels[0].narrowest else 1
    while len(levels) > kept and levels[-1].narrowest > width:
        levels.pop()
    level = levels[-1]
    matched = width in (level.width, level.narrowest)
    levels[-1] = Level(task, width, min(width, level.narrowest))
    return matched


def indent_message(task: Task, parent: Task | None) -> str:
    if parent is None:
        place = "a top-level task"
    else:
        place = f'a step of task {parent.number}, "{parent.text}"'
    return (
        f"the indent of task {task.number} matched no level: "
        f'"{task.text}" is now {place}'
    )


def parse_task_body(body: str) -> tuple[str, list[str], list[str]]:
    body = body.strip()
    match = FILES_RE.search(body)
    if match is None:
        return body, [], []
    text = body[: match.start()].strip()
    if not text:
        raise TrackerError("task text is empty")
    if match["ins"] and not match["outs"]:
        before = FILES_RE.search(text)
        if before is not None and before["outs"]:
            raise TrackerError("out: must follow in:")
    return (
        text,
        PATH_RE.findall(match["ins"] or ""),
        PATH_RE.findall(match["outs"] or ""),
    )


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
    levels: list[Level] = []
    corrected: list[tuple[Task, Task | None]] = []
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
        width = len(task_match.group("indent").expandtabs(TAB_STOP))
        text, ins, outs = parse_task_body(task_match.group("body"))
        number = task_match.group("number")
        task = Task(
            status=MARK_TO_STATUS[task_match.group("mark")],
            text=text,
            ins=ins,
            outs=outs,
            number=int(number) if number else None,
        )
        matched = place_task(levels, task, width)
        parent = levels[-2].task if len(levels) > 1 else None
        siblings = tasks if parent is None else parent.children
        siblings.append(task)
        if not matched:
            corrected.append((task, parent))
    reminder = REMINDER
    if reminder_at is not None:
        reminder = "\n".join(lines[reminder_at:]).strip("\n") + "\n"
    workday = Workday(
        slug=match.group("slug"),
        day=date.fromisoformat(match.group("day")),
        icon=icon,
        tasks=tasks,
        reminder=reminder,
    )
    workday.assign_numbers()
    workday.indent_messages = [
        indent_message(task, parent) for task, parent in corrected
    ]
    return workday


def write_workday(path: Path, workday: Workday) -> None:
    workday.assign_numbers()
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
    for task in workday.numbered_tasks():
        if task.number == number:
            return task
    raise TrackerError(f"task {number} is not in the workday")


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
    needle = incoming.without_numbers().render_tree()
    haystack = rendered_forest([task.without_numbers() for task in existing])
    width = len(needle)
    for start in range(len(haystack) - width + 1):
        if haystack[start : start + width] == needle:
            return True
    return False
