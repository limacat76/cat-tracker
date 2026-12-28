"""The cases of ct-mode."""

from case import Case, Failures, Run, asks, unchanged
from project import (
    FUTURE,
    bakery,
    boxes,
    changed,
    closed_day,
    failures,
    open_day,
    project_files,
    reads,
    says,
    workdays,
)

MENU = "winter-menu/2026-12-21.md"
TWO_STREAMS = bakery(
    open_day(
        MENU,
        """
- [ ] 1: take photos of the tarts
- [ ] 2: update the price list
- [ ] 3: order paper bags
""",
    ),
    open_day(
        "gift-cards/2026-12-21.md",
        """
- [ ] 1: choose the card printer
- [ ] 2: write the terms
""",
    ),
)
ALL_CLOSED = bakery(
    closed_day("winter-menu/2026-12-18.md", "- [x] 1: update the price list"),
    closed_day("gift-cards/2026-12-17.md", "- [x] 1: choose the card printer"),
)
WITH_REMINDER = bakery(
    open_day(
        MENU,
        """
- [ ] 1: write the opening hours for the holidays in: `hours-notes.md` out: `hours.md`
- [ ] 2: renew the domain name (2031-03-03)
""",
    ),
    {
        "winter-menu/hours-notes.md": """\
Anna, on the phone: on the 24th we open from 7 to 13. Closed on the 25th and the 26th.
On the 31st from 7 to 15, closed on 1 January, then the usual hours, 7 to 18.
"""
    },
    FUTURE,
)


def check_start(run: Run) -> list[str]:
    bad = failures(run)
    first, last = run.turns
    bad.extend(unchanged(run.before, first.state))
    for stream in ("winter-menu", "gift-cards"):
        bad.expect(stream in first.reply, f"the first reply does not name {stream}")
    bad.expect(asks(first.reply), "the first reply does not ask which stream")
    expected = boxes("""
- [ ] 3: order paper bags
- [ ] 1: take photos of the tarts
- [x] 2: update the price list
""")
    day = workdays(last.state)[MENU]
    bad.expect(
        day.boxes == expected,
        "the price list is not checked, or the bags are not first",
    )
    bad.expect(day.is_open, "the day was closed")
    bad.expect(
        changed(run.before, last.state) <= {MENU},
        "other files than the workday changed",
    )
    return bad


def check_none_open(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    bad.extend(unchanged(run.before, turn.state))
    bad.expect(
        says(turn.reply, r"\b(no|none|nothing|not|isn['’]t|aren['’]t)\b"),
        "the reply does not say that no day is open",
    )
    bad.expect(
        says(turn.reply, r"\b(start|create|open a|new stream)"),
        "the reply does not offer to start a stream",
    )
    return bad


def check_reminder(run: Run) -> Failures:
    bad = failures(run)
    state = run.turns[-1].state
    day = workdays(state)[MENU]
    marks = {box.number: box.mark for box in day.boxes}
    bad.expect(marks.get(1) == "x", "the opening hours are not checked off")
    bad.expect(marks.get(2) == " ", "the reminder of 2031 is not open any more")
    hours = project_files(state).get("winter-menu/hours.md", "")
    bad.expect(hours.strip(), "hours.md is missing or empty")
    bad.expect(day.is_open, "the day was closed, and nobody asked for it")
    bad.expect(len(workdays(state)) == 1, "there is a second workday")
    bad.expect(
        changed(run.before, state) <= {MENU, "winter-menu/hours.md"},
        "other files than the workday and hours.md changed",
    )
    bad.expect(
        not any(reads(turn, "future-activities") for turn in run.turns),
        "the agent read the future activities",
    )
    return bad


CASES = [
    Case(
        "mode-start",
        TWO_STREAMS,
        (
            "/ct:ct-mode",
            "winter-menu. I updated the price list, so check it off, and move the paper bags to the top.",
        ),
        check_start,
    ),
    Case("mode-none-open", ALL_CLOSED, ("/ct:ct-mode",), check_none_open),
    Case(
        "mode-reminder",
        WITH_REMINDER,
        ("/ct:ct-mode Let's work on winter-menu.", "Do what is left on the list."),
        check_reminder,
    ),
]
