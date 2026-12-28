from __future__ import annotations

import argparse
import sys

from .errors import TrackerError
from .ops import (
    add_files,
    add_task,
    check_task,
    close_day,
    find_open_days,
    merge_days,
    move_task,
    postpone_task,
    show_tasks,
    start_tracker,
    write_setup,
)
from .setup import DEFAULT_DAYS, detect_harness, resolve_setup
from .workday import Task, parse_task_body


def run(handler) -> int:
    try:
        result = handler()
    except TrackerError as exc:
        print(exc, file=sys.stderr)
        return 1
    if result:
        sys.stdout.reconfigure(errors="replace")
        print(result)
    return 0


class TaskOption(argparse.Action):
    """An option that --help shows and that parse_tasks reads before argparse."""

    def __call__(self, parser, namespace, values, option_string=None):
        name = self.option_strings[0]
        parser.error(f"write {name} in full, and its value as a separate argument")


def add_task_options(parser: argparse.ArgumentParser) -> None:
    group = parser.add_argument_group("tasks")
    group.add_argument(
        "--text", action=TaskOption, help="text of a task, repeat it for more tasks"
    )
    group.add_argument(
        "--in",
        action=TaskOption,
        nargs="+",
        metavar="FILE",
        help="files that the task of the --text before it reads",
    )
    group.add_argument(
        "--out",
        action=TaskOption,
        nargs="+",
        metavar="FILE",
        help="files that the task of the --text before it writes",
    )
    group.add_argument(
        "--done",
        action=TaskOption,
        nargs=0,
        help="the task of the --text before it is already finished",
    )


def parse_tasks(
    argv: list[str] | None, require_workday: bool
) -> tuple[argparse.Namespace, list[Task]]:
    parser = argparse.ArgumentParser()
    if require_workday:
        parser.add_argument("--workday", required=True)
        parser.add_argument("--parent", type=int)
        parser.add_argument("--at", type=int)
    else:
        parser.add_argument("--context", required=True)
        parser.add_argument("--day")
        parser.add_argument("--from", dest="source")
    add_task_options(parser)
    tokens = list(argv if argv is not None else sys.argv[1:])
    filtered: list[str] = []
    tasks: list[Task] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token == "--text":
            if index + 1 >= len(tokens):
                raise TrackerError("--text needs a value")
            tasks.append(Task(status="open", text=tokens[index + 1]))
            index += 2
            continue
        if token in {"--in", "--out", "--done"} and not tasks:
            raise TrackerError(f"{token} needs a preceding --text")
        if token == "--done":
            tasks[-1].status = "done"
            index += 1
            continue
        if token in {"--in", "--out"}:
            bucket = tasks[-1].ins if token == "--in" else tasks[-1].outs
            index += 1
            if index >= len(tokens) or tokens[index].startswith("--"):
                raise TrackerError(f"{token} needs at least one path")
            while index < len(tokens) and not tokens[index].startswith("--"):
                bucket.append(tokens[index])
                index += 1
            continue
        filtered.append(token)
        index += 1
    args = parser.parse_args(filtered)
    return args, [
        Task(task.status, *parse_task_body(task.render_body())) for task in tasks
    ]


def close_day_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--context", required=True)
    parser.add_argument("--day")
    parser.add_argument("--to")
    args = parser.parse_args(argv)
    return run(lambda: close_day(args.context, args.day, args.to))


def merge_days_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--context", required=True)
    args = parser.parse_args(argv)
    return run(lambda: merge_days(args.context))


def find_open_days_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--path")
    parser.add_argument("path_positional", nargs="?")
    args = parser.parse_args(argv)
    path = args.path or args.path_positional
    return run(lambda: find_open_days(path))


def postpone_task_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--context", required=True)
    parser.add_argument("--text")
    parser.add_argument("--from", dest="from_day")
    parser.add_argument("--task", type=int)
    parser.add_argument("--why")
    parser.add_argument("--slug")
    args = parser.parse_args(argv)
    return run(
        lambda: postpone_task(
            args.context, args.text, args.from_day, args.task, args.why, args.slug
        )
    )


def add_task_main(argv: list[str] | None = None) -> int:
    def handler() -> str:
        args, tasks = parse_tasks(argv, require_workday=True)
        return add_task(args.workday, tasks, args.parent, args.at)

    return run(handler)


def start_tracker_main(argv: list[str] | None = None) -> int:
    def handler() -> str:
        args, tasks = parse_tasks(argv, require_workday=False)
        return start_tracker(args.context, args.day, args.source, tasks)

    return run(handler)


def show_tasks_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workday", required=True)
    args = parser.parse_args(argv)
    return run(lambda: show_tasks(args.workday))


def move_task_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workday", required=True)
    parser.add_argument("--task", type=int, required=True)
    parser.add_argument("--parent", type=int)
    parser.add_argument("--at", type=int)
    args = parser.parse_args(argv)
    return run(lambda: move_task(args.workday, args.task, args.parent, args.at))


def check_task_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workday", required=True)
    parser.add_argument("--task", type=int, required=True)
    parser.add_argument("--reopen", action="store_true")
    args = parser.parse_args(argv)
    return run(lambda: check_task(args.workday, args.task, args.reopen))


def add_files_main(marker: str, argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workday", required=True)
    parser.add_argument("--task", type=int, required=True)
    parser.add_argument(f"--{marker}", dest="files", nargs="+", required=True)
    args = parser.parse_args(argv)
    return run(lambda: add_files(args.workday, args.task, marker, args.files))


def setup_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", nargs="+")
    parser.add_argument("--saturday", action="store_true")
    parser.add_argument("--sunday", action="store_true")
    parser.add_argument("--harness", choices=("grok", "claude", "cursor"))
    parser.add_argument("--project", action="store_true")
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args(argv)
    if args.show:
        days, source = resolve_setup()
        harness = args.harness or detect_harness()
        origin = "default" if source is None else str(source.resolve())
        return run(lambda: f"{harness}: {' '.join(days)}\nsource: {origin}")
    days = list(args.days) if args.days else list(DEFAULT_DAYS)
    if args.saturday and "saturday" not in days:
        days.append("saturday")
    if args.sunday and "sunday" not in days:
        days.append("sunday")
    return run(lambda: write_setup(days, args.harness, args.project))
