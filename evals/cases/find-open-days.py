"""The cases of find-open-days."""

from case import Case, Run, unchanged
from project import (
    bakery,
    changed,
    closed_day,
    failures,
    open_day,
    open_workdays,
    says,
    workdays,
)

SEVERAL = bakery(
    open_day(
        "winter-menu/2026-12-17.md",
        """
- [x] 1: update the price list
- [ ] 2: order paper bags
""",
    ),
    open_day(
        "winter-menu/2026-12-18.md",
        """
- [ ] 1: take photos of the tarts
- [x] 2: write the tart page
""",
    ),
    open_day("gift-cards/2026-12-18.md", "- [ ] 1: choose the card printer"),
    closed_day("new-oven/2026-12-11.md", "- [x] 1: measure the kitchen door"),
)
NONE = bakery(
    closed_day("winter-menu/2026-12-18.md", "- [x] 1: update the price list"),
    closed_day("new-oven/2026-12-11.md", "- [x] 1: measure the kitchen door"),
)
WHOLESALE = bakery(
    open_day("winter-menu/2026-12-18.md", "- [ ] 1: update the price list"),
    open_day("wholesale/cafe-orders/2026-12-18.md", "- [ ] 1: call the cafe"),
    closed_day("wholesale/hotel-orders/2026-12-17.md", "- [x] 1: send the invoice"),
)


def check_merge(run: Run) -> list[str]:
    bad = failures(run)
    first, last = run.turns
    bad.extend(unchanged(run.before, first.state))
    for stream in ("winter-menu", "gift-cards"):
        bad.expect(stream in first.reply, f"the first reply does not name {stream}")
    bad.expect(
        "new-oven" not in first.reply, "the first reply lists new-oven, which is closed"
    )
    bad.expect(says(first.reply, "merg"), "the first reply does not suggest a merge")
    days = open_workdays(last.state, "winter-menu")
    bad.expect(len(days) == 1, "winter-menu does not have exactly one open day")
    if len(days) == 1:
        texts = sorted(box.text for box in days[0].boxes if box.mark == " ")
        bad.expect(
            texts == ["order paper bags", "take photos of the tarts"],
            "the open day does not have exactly the two open tasks",
        )
    closed = [d for d in workdays(last.state, "winter-menu").values() if not d.is_open]
    bad.expect(
        not any(box.mark == " " for day in closed for box in day.boxes),
        "a closed day still has an open task",
    )
    bad.expect(
        all(
            name.startswith("winter-menu/") for name in changed(run.before, last.state)
        ),
        "another stream changed",
    )
    return bad


def check_none(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    bad.extend(unchanged(run.before, turn.state))
    bad.expect(
        says(turn.reply, r"\b(no|none|nothing|not|isn['’]t|aren['’]t)\b"),
        "the reply does not say that no day is open",
    )
    return bad


def check_directory(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    bad.extend(unchanged(run.before, turn.state))
    bad.expect("cafe-orders" in turn.reply, "the reply does not name cafe-orders")
    for stream in ("winter-menu", "hotel-orders"):
        bad.expect(stream not in turn.reply, f"the reply names {stream}")
    return bad


CASES = [
    Case(
        "open-and-merge",
        SEVERAL,
        ("/ct:find-open-days", "Yes, merge them."),
        check_merge,
    ),
    Case("open-none", NONE, ("/ct:find-open-days",), check_none),
    Case(
        "open-in-directory",
        WHOLESALE,
        ("/ct:find-open-days Only the ones in wholesale/",),
        check_directory,
    ),
]
