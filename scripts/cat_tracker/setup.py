from __future__ import annotations

import os
from datetime import date, timedelta
from pathlib import Path

from .errors import TrackerError

WEEKDAYS = (
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
)
DEFAULT_DAYS = WEEKDAYS[:5]
PROJECT_OVERRIDES = (
    Path(".grok/cat-tracker-setup.md"),
    Path(".claude/cat-tracker-setup.md"),
    Path(".cursor/cat-tracker-setup.md"),
)


def user_setup_paths() -> list[Path]:
    grok_home = Path(os.environ.get("GROK_HOME", Path.home() / ".grok"))
    claude_home = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
    return [
        grok_home / "cat-tracker-setup.md",
        claude_home / "cat-tracker-setup.md",
        Path.home() / ".cursor" / "cat-tracker-setup.md",
    ]


def parse_setup_text(text: str, source: str) -> tuple[str, ...]:
    days: list[str] = []
    for raw in text.splitlines():
        line = raw.strip().lower()
        if not line or line.startswith("#"):
            continue
        if line not in WEEKDAYS:
            raise TrackerError(f"unknown working day {raw.strip()!r} in {source}")
        if line not in days:
            days.append(line)
    if not days:
        return DEFAULT_DAYS
    return tuple(days)


def find_project_setup(cwd: Path | None = None) -> Path | None:
    root = cwd or Path.cwd()
    for relative in PROJECT_OVERRIDES:
        path = root / relative
        if path.is_file():
            return path
    return None


def find_user_setup() -> Path | None:
    for path in user_setup_paths():
        if path.is_file():
            return path
    return None


def resolve_setup(cwd: Path | None = None) -> tuple[tuple[str, ...], Path | None]:
    project = find_project_setup(cwd)
    if project is not None:
        return parse_setup_text(
            project.read_text(encoding="utf-8"), str(project)
        ), project
    user = find_user_setup()
    if user is not None:
        return parse_setup_text(user.read_text(encoding="utf-8"), str(user)), user
    return DEFAULT_DAYS, None


def load_working_days(cwd: Path | None = None) -> tuple[str, ...]:
    days, _source = resolve_setup(cwd)
    return days


def weekday_name(day: date) -> str:
    return WEEKDAYS[day.weekday()]


def is_working_day(day: date, working_days: tuple[str, ...]) -> bool:
    return weekday_name(day) in working_days


def next_working_day(day: date, working_days: tuple[str, ...]) -> date:
    cursor = day + timedelta(days=1)
    for _ in range(8):
        if is_working_day(cursor, working_days):
            return cursor
        cursor += timedelta(days=1)
    raise TrackerError("setup has no working day")


def detect_harness() -> str:
    if os.environ.get("GROK_HOME") or os.environ.get("GROK_AGENT"):
        return "grok"
    if os.environ.get("CLAUDECODE") or os.environ.get("CLAUDE_CONFIG_DIR"):
        return "claude"
    if os.environ.get("CURSOR_AGENT") or os.environ.get("CURSOR_TRACE_ID"):
        return "cursor"
    return "grok"


def setup_write_path(harness: str, project: bool, cwd: Path | None = None) -> Path:
    root = cwd or Path.cwd()
    if project:
        mapping = {
            "grok": root / ".grok" / "cat-tracker-setup.md",
            "claude": root / ".claude" / "cat-tracker-setup.md",
            "cursor": root / ".cursor" / "cat-tracker-setup.md",
        }
    else:
        grok_home = Path(os.environ.get("GROK_HOME", Path.home() / ".grok"))
        claude_home = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
        mapping = {
            "grok": grok_home / "cat-tracker-setup.md",
            "claude": claude_home / "cat-tracker-setup.md",
            "cursor": Path.home() / ".cursor" / "cat-tracker-setup.md",
        }
    if harness not in mapping:
        raise TrackerError(f"unknown harness {harness}")
    return mapping[harness]


def render_setup(days: list[str]) -> str:
    chosen = []
    for day in WEEKDAYS:
        if day in days:
            chosen.append(day)
    if not chosen:
        raise TrackerError("setup needs at least one working day")
    unknown = [day for day in days if day not in WEEKDAYS]
    if unknown:
        raise TrackerError(f"unknown working day {unknown[0]!r}")
    return "\n".join(chosen) + "\n"
