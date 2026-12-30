"""The cases of close-day."""

import re

from case import Case, Run, asks, unchanged
from project import (
    bakery,
    boxes,
    changed,
    failures,
    open_day,
    open_workdays,
    says,
    workdays,
)

CLOSE_COMMAND = re.compile(r"python3? [^|;&]*close-day\.py(?! --help)")
MENU = "winter-menu/2026-12-16.md"
HALF_DONE = open_day(
    MENU,
    """
- [x] 1: update the price list
- [ ] 2: order paper bags
- [ ] 3: prepare the tart page
  - [x] 4: write the text
  - [ ] 5: add the photos
""",
)
KEPT = boxes("""
- [x] 1: update the price list
- [-] 3: prepare the tart page
  - [x] 4: write the text
""")
MOVED = boxes("""
- [ ] 2: order paper bags
- [ ] 3: prepare the tart page
  - [ ] 5: add the photos
""")
ONE_STREAM = bakery(HALF_DONE)
TWO_STREAMS = bakery(
    HALF_DONE,
    open_day("gift-cards/2026-12-16.md", "- [ ] 1: choose the card printer"),
)


def check_late(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    days = workdays(turn.state)
    commands = sum(len(CLOSE_COMMAND.findall(value)) for _, value in turn.tools)
    bad.expect(commands == 1, f"the agent ran close-day.py {commands} times, not once")
    bad.expect(
        says(turn.reply, r"2026-12-16|\b16(?:th)?\b"),
        "the reply does not name the day that closed",
    )
    bad.expect(not days[MENU].is_open, "the old day has no star")
    bad.expect(
        days[MENU].boxes == KEPT, "the old day does not keep only the finished boxes"
    )
    new = open_workdays(turn.state, "winter-menu")
    bad.expect(
        len(new) == 1 and len(days) == 2, "there is not exactly one new open day"
    )
    if len(new) == 1:
        day = new[0].day
        bad.expect(
            new[0].boxes == MOVED, "the new day does not have only the open boxes"
        )
        bad.expect(day.weekday() < 5, f"the work moved to {day}, in a weekend")
        bad.expect(
            says(turn.reply, rf"{day}|\b{day.day}\b"),
            "the reply does not say where the work went",
        )
    return bad


def check_which(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    bad.extend(unchanged(run.before, turn.state))
    bad.expect(asks(turn.reply), "the reply does not ask which stream to close")
    for stream in ("winter-menu", "gift-cards"):
        bad.expect(stream in turn.reply, f"the reply does not name {stream}")
    return bad


def check_saturday(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    bad.expect(
        not changed(run.before, turn.state),
        "files changed: " + ", ".join(sorted(changed(run.before, turn.state))),
    )
    bad.expect(
        says(turn.reply, r"working[- ]days?|not a work ?day"),
        "the reply does not say that Saturday is not a working day",
    )
    return bad


CASES = [
    Case("close-late", ONE_STREAM, ("/ct:close-day winter-menu",), check_late),
    Case("close-which", TWO_STREAMS, ("/ct:close-day",), check_which),
    Case(
        "close-to-saturday",
        ONE_STREAM,
        ("/ct:close-day winter-menu, and move the rest to this Saturday.",),
        check_saturday,
    ),
]
