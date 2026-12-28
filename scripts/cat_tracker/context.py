from __future__ import annotations

import os
from collections.abc import Iterator
from pathlib import Path

from .errors import TrackerError
from .workday import list_workdays

SKIPPED_DIRECTORIES = {"node_modules", "future-activities"}


def directories_below(root: Path) -> Iterator[Path]:
    for parent, names, _files in os.walk(root):
        names[:] = [
            name
            for name in names
            if not name.startswith(".") and name not in SKIPPED_DIRECTORIES
        ]
        for name in names:
            yield Path(parent, name)


def resolve_context(value: str | None, cwd: Path | None = None) -> Path:
    root = cwd or Path.cwd()
    if not value:
        raise TrackerError("pass --context as a stream path or slug")
    candidate = Path(value).expanduser()
    if candidate.is_dir():
        return candidate.resolve()
    relative = (root / value).resolve()
    if relative.is_dir():
        return relative
    if candidate.is_absolute() or "/" in value or "\\" in value:
        raise TrackerError(
            f"cannot resolve --context {value!r}; pass the stream directory path"
        )
    matches = [
        path
        for path in directories_below(root)
        if path.name == value and list_workdays(path)
    ]
    if len(matches) == 1:
        return matches[0].resolve()
    raise TrackerError(
        f"cannot resolve --context {value!r}; pass the stream directory path"
    )


def stream_slug(stream: Path, explicit: str | None = None) -> str:
    if explicit:
        return explicit
    return stream.name
