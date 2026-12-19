from __future__ import annotations

import argparse
import sys

from .errors import TrackerError
from .ops import (
    add_out,
    add_task,
    check_task,
    close_day,
    find_open_days,
    merge_days,
    move_task,
    postpone_task,
    start_tracker,
    write_setup,
)
from .setup import DEFAULT_DAYS, detect_harness, resolve_setup


def run(handler) -> int:
    try:
        result = handler()
    except TrackerError as exc:
        print(exc, file=sys.stderr)
        return 1
    if result:
        print(result)
    return 0


def parse_task_groups(
    argv: list[str] | None, require_workday: bool
) -> tuple[argparse.Namespace, list[str], list[tuple[list[str], list[str]]]]:
    parser = argparse.ArgumentParser()
    if require_workday:
        parser.add_argument("--workday", required=True)
        parser.add_argument("--parent", type=int)
        parser.add_argument("--at", type=int)
    else:
        parser.add_argument("--context", required=True)
        parser.add_argument("--day")
        parser.add_argument("--from", dest="source")
    tokens = list(argv if argv is not None else sys.argv[1:])
    filtered: list[str] = []
    texts: list[str] = []
    groups: list[tuple[list[str], list[str]]] = []
    current = -1
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token == "--text":
            if index + 1 >= len(tokens):
                raise TrackerError("--text needs a value")
            texts.append(tokens[index + 1])
            groups.append(([], []))
            current += 1
            index += 2
            continue
        if token in {"--in", "--out"}:
            if current < 0:
                raise TrackerError(f"{token} needs a preceding --text")
            bucket = groups[current][0] if token == "--in" else groups[current][1]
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
    return args, texts, groups


def close_day_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="close-day")
    parser.add_argument("--context", required=True)
    parser.add_argument("--day")
    parser.add_argument("--to")
    args = parser.parse_args(argv)
    return run(lambda: close_day(args.context, args.day, args.to))


def merge_days_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="merge-days")
    parser.add_argument("--context", required=True)
    args = parser.parse_args(argv)
    return run(lambda: merge_days(args.context))


def find_open_days_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="find-open-days")
    parser.add_argument("--path")
    parser.add_argument("path_positional", nargs="?")
    args = parser.parse_args(argv)
    path = args.path or args.path_positional
    return run(lambda: find_open_days(path))


def postpone_task_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="postpone-task")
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
        args, texts, groups = parse_task_groups(argv, require_workday=True)
        return add_task(args.workday, texts, groups, args.parent, args.at)

    return run(handler)


def start_tracker_main(argv: list[str] | None = None) -> int:
    def handler() -> str:
        args, texts, groups = parse_task_groups(argv, require_workday=False)
        return start_tracker(args.context, args.day, args.source, texts, groups)

    return run(handler)


def move_task_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="move-task")
    parser.add_argument("--workday", required=True)
    parser.add_argument("--task", type=int, required=True)
    parser.add_argument("--parent", type=int)
    parser.add_argument("--at", type=int)
    args = parser.parse_args(argv)
    return run(lambda: move_task(args.workday, args.task, args.parent, args.at))


def check_task_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="check-task")
    parser.add_argument("--workday", required=True)
    parser.add_argument("--task", type=int, required=True)
    args = parser.parse_args(argv)
    return run(lambda: check_task(args.workday, args.task))


def add_out_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="add-out")
    parser.add_argument("--workday", required=True)
    parser.add_argument("--task", type=int, required=True)
    parser.add_argument("--out", dest="outs", nargs="+", required=True)
    args = parser.parse_args(argv)
    return run(lambda: add_out(args.workday, args.task, args.outs))


def setup_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="setup-cat-tracker")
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
