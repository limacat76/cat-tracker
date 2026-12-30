from __future__ import annotations

import os
import re
from datetime import date, datetime, timedelta
from pathlib import Path

from .context import directories_below, resolve_context, stream_slug
from .errors import NotAWorkdayError, TrackerError
from .setup import (
    detect_harness,
    find_project_setup,
    is_working_day,
    load_working_days,
    next_working_day,
    render_setup,
    setup_write_path,
)
from .workday import (
    CLOSED_ICON,
    OPEN_ICON,
    REMINDER,
    Task,
    Workday,
    already_present,
    contains_task,
    list_workdays,
    parse_workday,
    remove_task,
    split_for_close,
    task_by_number,
    write_workday,
)

FUTURE_INDEX = """# Future activities

Do not resume these. They are out of scope for the current stream.
"""


def today() -> date:
    override = os.environ.get("CAT_TRACKER_TODAY")
    return parse_day(override) if override else date.today()


def parse_day(value: str | None, default: date | None = None) -> date:
    if value is None:
        return default or today()
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise TrackerError(f"invalid date {value}") from exc


def workday_path(stream: Path, day: date) -> Path:
    return stream / f"{day.isoformat()}.md"


def load_workday(path: Path) -> Workday:
    if not path.is_file():
        raise TrackerError(f"missing workday {path}")
    return parse_workday(path)


def load_day(stream: Path, day: date) -> Workday:
    path = workday_path(stream, day)
    workday = load_workday(path)
    if workday.day != day:
        raise TrackerError(f"{path} headline date does not match the file name")
    return workday


def new_workday(slug: str, day: date, tasks: list[Task] | None = None) -> Workday:
    return Workday(
        slug=slug, day=day, icon=OPEN_ICON, tasks=tasks or [], reminder=REMINDER
    )


def append_tasks(workday: Workday, incoming: list[Task]) -> None:
    for task in incoming:
        if not already_present(workday.tasks, task):
            workday.tasks.append(task)


def days_to_close(stream: Path) -> list[date]:
    now = today()
    # Today goes first, so that an unreadable older day does not stop its close.
    if workday_path(stream, now).is_file() and load_day(stream, now).open:
        return [now]
    days = [parse_day(path.stem) for path, _workday in open_days(stream)]
    earlier = [day for day in days if day < now]
    if earlier:
        return earlier
    if days:
        raise TrackerError(
            f"{stream.name} has no open day until {days[0].isoformat()}; "
            "pass --day to close it"
        )
    raise TrackerError(f"{stream.name} has no open day")


def close_day(
    context: str,
    day_value: str | None = None,
    to_value: str | None = None,
    cwd: Path | None = None,
) -> str:
    stream = resolve_context(context, cwd)
    days = days_to_close(stream) if day_value is None else [parse_day(day_value)]
    sources = [load_day(stream, day) for day in days]
    working_days = load_working_days(cwd)
    if to_value:
        dest_day = parse_day(to_value)
        if not is_working_day(dest_day, working_days):
            raise TrackerError(f"{dest_day.isoformat()} is not a working day")
        if dest_day in days:
            raise TrackerError(
                f"cannot move tasks to {dest_day.isoformat()}, because that day closes"
            )
    elif days[0] < today():
        yesterday = today() - timedelta(days=1)
        dest_day = next_working_day(yesterday, working_days)
        dest_day = skip_closed_days(stream, dest_day, working_days)
    else:
        dest_day = next_working_day(days[0], working_days)
    closed: list[str] = []
    messages: list[str] = []
    incoming: list[Task] = []
    for source in sources:
        kept: list[Task] = []
        moved: list[Task] = []
        for task in source.tasks:
            keep, move = split_for_close(task)
            if keep is not None:
                kept.append(keep)
            if move is not None:
                moved.append(move)
        source.tasks = kept
        source.icon = CLOSED_ICON
        line = f"closed {source.day.isoformat()}"
        if moved:
            line += f" -> {dest_day.isoformat()}"
        closed.append(line)
        messages.extend(source.indent_messages)
        incoming.extend(moved)
    if incoming:
        dest_path = workday_path(stream, dest_day)
        if dest_path.is_file():
            dest = parse_workday(dest_path)
            if not dest.open:
                raise TrackerError(f"{dest_path} is already closed")
        else:
            dest = new_workday(sources[0].slug, dest_day)
        append_tasks(dest, incoming)
        write_workday(dest_path, dest)
        messages.extend(dest.indent_messages)
    for source in sources:
        write_workday(workday_path(stream, source.day), source)
    return "\n".join([*closed, *messages])


def open_days(stream: Path) -> list[tuple[Path, Workday]]:
    found: list[tuple[Path, Workday]] = []
    for path in list_workdays(stream):
        try:
            workday = parse_workday(path)
        except NotAWorkdayError:
            continue
        if workday.open:
            found.append((path, workday))
    return found


def open_day_names(stream: Path) -> str:
    return ", ".join(workday.day.isoformat() for _path, workday in open_days(stream))


def require_open(path: Path, workday: Workday) -> None:
    if workday.open:
        return
    names = open_day_names(path.parent)
    hint = f"; the open day is {names}" if names else ""
    raise TrackerError(f"{path} is closed{hint}")


def skip_closed_days(stream: Path, day: date, working_days: tuple[str, ...]) -> date:
    while True:
        path = workday_path(stream, day)
        if not path.is_file() or parse_workday(path).open:
            return day
        day = next_working_day(day, working_days)


def merge_destination(stream: Path, working_days: tuple[str, ...]) -> date:
    day = today()
    if not workday_path(stream, day).is_file() and not is_working_day(
        day, working_days
    ):
        day = next_working_day(day, working_days)
    return skip_closed_days(stream, day, working_days)


def merge_days(context: str, cwd: Path | None = None) -> str:
    stream = resolve_context(context, cwd)
    opens = open_days(stream)
    if len(opens) < 2:
        return "nothing to merge"
    working_days = load_working_days(cwd)
    dest_day = merge_destination(stream, working_days)
    dest_path = workday_path(stream, dest_day)
    slug = opens[0][1].slug
    dest = None
    for path, workday in opens:
        if workday.day == dest_day:
            dest = workday
            break
    if dest is None:
        if dest_path.is_file():
            dest = parse_workday(dest_path)
            if not dest.open:
                raise TrackerError(f"{dest_path} is already closed")
        else:
            dest = new_workday(slug, dest_day)
    moved_from: list[str] = []
    messages: list[str] = []
    for path, workday in opens:
        if workday.day == dest_day:
            continue
        kept: list[Task] = []
        moved: list[Task] = []
        for task in workday.tasks:
            keep, move = split_for_close(task)
            if keep is not None:
                kept.append(keep)
            if move is not None:
                moved.append(move)
        append_tasks(dest, moved)
        workday.tasks = kept
        workday.icon = CLOSED_ICON
        write_workday(path, workday)
        moved_from.append(workday.day.isoformat())
        messages.extend(workday.indent_messages)
    write_workday(dest_path, dest)
    if not moved_from:
        return "nothing to merge"
    merged = f"merged {', '.join(moved_from)} -> {dest_day.isoformat()}"
    return "\n".join([merged, *messages, *dest.indent_messages])


def find_open_days(path_value: str | None = None, cwd: Path | None = None) -> str:
    root = Path(path_value).expanduser() if path_value else (cwd or Path.cwd())
    if not root.exists():
        raise TrackerError(f"path {root} does not exist")
    streams: dict[Path, list[str]] = {}
    for directory in [root, *directories_below(root)]:
        days = []
        for workday_file in list_workdays(directory):
            try:
                workday = parse_workday(workday_file)
            except TrackerError:
                continue
            if workday.open:
                days.append(workday.day.isoformat())
        if days:
            streams[directory.resolve()] = days
    lines = []
    for directory in sorted(streams, key=lambda item: str(item)):
        lines.append(" ".join([directory.name, *streams[directory]]))
    return "\n".join(lines)


def slugify(text: str) -> str:
    slug = text.strip().lower()
    slug = slug.replace("'", "")
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    slug = slug.strip("-")
    return slug or "activity"


def postpone_task(
    context: str,
    text: str | None = None,
    from_day: str | None = None,
    task_number: int | None = None,
    why: str | None = None,
    slug: str | None = None,
    cwd: Path | None = None,
) -> str:
    stream = resolve_context(context, cwd)
    source_task = None
    workday = None
    workday_file = None
    if from_day or task_number is not None:
        if not from_day or task_number is None:
            raise TrackerError("postpone from a checkbox needs --from and --task")
        day = parse_day(from_day)
        workday_file = workday_path(stream, day)
        workday = load_day(stream, day)
        source_task = task_by_number(workday, task_number)
        if not text:
            text = source_task.text
    if not text:
        raise TrackerError("pass --text or --from with --task")
    file_slug = slug or slugify(text)
    future_dir = stream / "future-activities"
    future_dir.mkdir(parents=True, exist_ok=True)
    handoff = future_dir / f"{file_slug}.md"
    stamp = f"{today().isoformat()} {datetime.now():%H:%M}"
    reason = why or "fuori da questo stream. Il lavoro si farà in un nuovo stream."
    body = [
        f"# {text}",
        "",
        f"- postponed: {stamp}",
        f"- why: {reason}",
    ]
    if source_task is not None:
        paths = source_task.ins + source_task.outs
        if paths:
            body.append("- existing paths: " + ", ".join(f"`{path}`" for path in paths))
    body.extend(["", "Non riprendere questo file durante il lavoro corrente.", ""])
    if not handoff.exists():
        handoff.write_text("\n".join(body), encoding="utf-8")
    index = stream / "future-activities.md"
    entry = f"- [ ] {text}. see `future-activities/{file_slug}.md`"
    if index.is_file():
        current = index.read_text(encoding="utf-8")
        if entry not in current:
            if not current.endswith("\n"):
                current += "\n"
            index.write_text(current + entry + "\n", encoding="utf-8")
    else:
        index.write_text(FUTURE_INDEX + "\n" + entry + "\n", encoding="utf-8")
    if workday is not None and source_task is not None and workday_file is not None:
        remove_task(workday, source_task)
        write_workday(workday_file, workday)
        return "\n".join([str(handoff), *workday.indent_messages])
    return str(handoff)


def save_workday(path: Path, workday: Workday, message: str) -> str:
    write_workday(path, workday)
    return "\n".join([*workday.indent_messages, message, "", workday.render_boxes()])


def show_tasks(workday_file: str) -> str:
    path = Path(workday_file)
    workday = load_workday(path)
    if workday.open and workday.render() != path.read_text(encoding="utf-8"):
        write_workday(path, workday)
        if workday.indent_messages:
            return "\n".join([*workday.indent_messages, "", workday.render_boxes()])
    return workday.render_boxes()


def add_task(
    workday_file: str,
    tasks: list[Task],
    parent: int | None = None,
    at: int | None = None,
) -> str:
    path = Path(workday_file)
    workday = load_workday(path)
    if not tasks:
        raise TrackerError("pass at least one --text")
    require_open(path, workday)
    insert_among_siblings(sibling_list(workday, parent), tasks, at)
    return save_workday(path, workday, f"added {len(tasks)} task(s)")


def sibling_list(workday: Workday, parent: int | None) -> list[Task]:
    if parent is None:
        return workday.tasks
    return task_by_number(workday, parent).children


def insert_among_siblings(
    siblings: list[Task], tasks: list[Task], at: int | None
) -> None:
    if at is None:
        siblings.extend(tasks)
        return
    if at < 1 or at > len(siblings) + 1:
        raise TrackerError(f"--at {at} is out of range")
    for offset, task in enumerate(tasks):
        siblings.insert(at - 1 + offset, task)


def move_task(
    workday_file: str,
    task_number: int,
    parent: int | None = None,
    at: int | None = None,
) -> str:
    path = Path(workday_file)
    workday = load_workday(path)
    task = task_by_number(workday, task_number)
    dest_parent = None if parent is None else task_by_number(workday, parent)
    if dest_parent is not None and contains_task(task, dest_parent):
        raise TrackerError("cannot move a task under itself")
    remove_task(workday, task)
    siblings = workday.tasks if dest_parent is None else dest_parent.children
    insert_among_siblings(siblings, [task], at)
    return save_workday(path, workday, f"moved task {task_number}: {task.text}")


def check_task(workday_file: str, task_number: int, reopen: bool = False) -> str:
    path = Path(workday_file)
    workday = load_workday(path)
    if reopen:
        require_open(path, workday)
    task = task_by_number(workday, task_number)
    verb = "reopen" if reopen else "check"
    if task.status == "partial":
        raise TrackerError(f"cannot {verb} a partial tree marker")
    task.status = "open" if reopen else "done"
    return save_workday(path, workday, f"{verb}ed task {task_number}: {task.text}")


def add_files(
    workday_file: str, task_number: int, marker: str, files: list[str]
) -> str:
    path = Path(workday_file)
    workday = load_workday(path)
    task = task_by_number(workday, task_number)
    paths = task.ins if marker == "in" else task.outs
    for item in files:
        if item not in paths:
            paths.append(item)
    return save_workday(path, workday, f"updated {marker}: on task {task_number}")


def reopen_as_intent(task: Task) -> Task:
    copy = task.without_numbers()
    for node in copy.walk():
        node.status = "open"
    return copy


def collect_intent(stream: Path) -> list[Task]:
    collected: list[Task] = []
    seen: set[tuple[str, ...]] = set()
    for path in list_workdays(stream):
        workday = parse_workday(path)
        for task in workday.tasks:
            intent = reopen_as_intent(task)
            key = tuple(intent.render_tree())
            if key in seen:
                continue
            seen.add(key)
            collected.append(intent)
    return collected


def start_tracker(
    context: str,
    day_value: str | None = None,
    source: str | None = None,
    new_tasks: list[Task] | None = None,
    cwd: Path | None = None,
) -> str:
    root = cwd or Path.cwd()
    stream = Path(context).expanduser()
    if not stream.is_absolute():
        stream = (root / context).resolve()
    else:
        stream = stream.resolve()
    names = open_day_names(stream)
    if names:
        raise TrackerError(f"{stream.name} already has an open day: {names}")
    if day_value is not None:
        day = parse_day(day_value)
    else:
        day = skip_closed_days(stream, today(), load_working_days(cwd))
    path = workday_path(stream, day)
    if path.exists():
        raise TrackerError(f"{path} already exists")
    tasks: list[Task] = []
    if source:
        origin = resolve_context(source, cwd)
        tasks.extend(collect_intent(origin))
    tasks.extend(new_tasks or [])
    if not tasks:
        raise TrackerError("start-tracker.py needs --text or --from")
    created = not stream.is_dir()
    stream.mkdir(parents=True, exist_ok=True)
    ignore = stream / ".gitignore"
    if created:
        ignore.write_text("*\n", encoding="utf-8")
    write_workday(path, new_workday(stream_slug(stream), day, tasks))
    if created:
        return f"{path}\nignored by git: {ignore}"
    return str(path)


def write_setup(
    days: list[str],
    harness: str | None = None,
    project: bool = False,
    cwd: Path | None = None,
) -> str:
    path = setup_write_path(harness or detect_harness(), project, cwd)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_setup(days), encoding="utf-8")
    lines = [str(path.resolve())]
    if not project:
        override = find_project_setup(cwd)
        if override is not None:
            lines.append(f"warning: project override still wins: {override.resolve()}")
    return "\n".join(lines)
