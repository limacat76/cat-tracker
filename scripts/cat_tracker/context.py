from __future__ import annotations

from pathlib import Path

from .errors import TrackerError
from .workday import list_workdays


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
        for path in root.rglob(value)
        if path.is_dir() and path.name == value and list_workdays(path)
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
