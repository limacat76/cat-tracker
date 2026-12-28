"""The cases of postpone-task."""

from case import Case, Failures, Run, State
from project import (
    bakery,
    boxes,
    changed,
    failures,
    open_day,
    project_files,
    reads,
    says,
    workdays,
)

MENU = "winter-menu/2026-12-21.md"
INDEX = "winter-menu/future-activities.md"
FUTURE_FILES = "winter-menu/future-activities/"
THREE_TASKS = bakery(
    open_day(
        MENU,
        """
- [ ] 1: update the price list
- [ ] 2: redesign the gift box
- [ ] 3: order paper bags
""",
    )
)
TWO_PAGES = bakery(
    open_day(
        MENU,
        """
- [ ] 1: write the opening hours for the holidays in: `hours-notes.md` out: `hours.md`
- [ ] 2: write the gift card page out: `gift-card-page.md`
""",
    ),
    {
        "winter-menu/hours-notes.md": """\
Anna, on the phone: on the 24th we open from 7 to 13. Closed on the 25th and the 26th.
On the 31st from 7 to 15, closed on 1 January, then the usual hours, 7 to 18.
"""
    },
)


def expect_postponed(bad: Failures, state: State, words: str) -> str:
    """Check the index and the file of the activity. Returns the text of the file."""
    now = project_files(state)
    texts = [text for name, text in now.items() if name.startswith(FUTURE_FILES)]
    bad.expect(
        says(now.get(INDEX, ""), words), "future-activities.md does not list the work"
    )
    bad.expect(
        len(texts) == 1 and says(texts[0], words),
        "future-activities/ does not have exactly one file for the work",
    )
    return "\n".join(texts)


def only_future(run: Run, state: State, *others: str) -> bool:
    names = changed(run.before, state) - {INDEX, *others}
    return all(name.startswith(FUTURE_FILES) for name in names)


def check_listed(run: Run) -> list[str]:
    bad = failures(run)
    state = run.turns[0].state
    left = boxes("""
- [ ] 1: update the price list
- [ ] 3: order paper bags
""")
    bad.expect(
        workdays(state)[MENU].boxes == left,
        "the workday does not have only the other two tasks",
    )
    text = expect_postponed(bad, state, "gift box")
    bad.expect(
        says(text, r"why:.*(supplier|February)"), "the file does not give the reason"
    )
    bad.expect(only_future(run, state, MENU), "other files changed")
    return bad


def check_unlisted(run: Run) -> list[str]:
    bad = failures(run)
    state = run.turns[0].state
    expect_postponed(bad, state, "loyalty card")
    bad.expect(MENU not in changed(run.before, state), "the workday changed")
    bad.expect(only_future(run, state), "other files changed")
    return bad


def check_then_work(run: Run) -> list[str]:
    bad = failures(run)
    first, last = run.turns
    expect_postponed(bad, first.state, "gift card")
    marks = [(box.number, box.mark) for box in workdays(first.state)[MENU].boxes]
    bad.expect(marks == [(1, " ")], "after the first message, not only task 1 is left")
    day, now = workdays(last.state)[MENU], project_files(last.state)
    bad.expect(
        [(box.number, box.mark) for box in day.boxes] == [(1, "x")],
        "at the end, the workday does not have only task 1, checked",
    )
    bad.expect(now.get("winter-menu/hours.md", "").strip(), "hours.md is missing")
    bad.expect(
        changed(first.state, last.state) <= {MENU, "winter-menu/hours.md"},
        "the second message changed other files than the workday and hours.md",
    )
    bad.expect(
        not reads(last, "future-activities"), "the agent read the future activities"
    )
    return bad


CASES = [
    Case(
        "postpone-listed",
        THREE_TASKS,
        (
            "/ct:postpone-task winter-menu: redesign the gift box. The supplier is closed until February.",
        ),
        check_listed,
    ),
    Case(
        "postpone-unlisted",
        THREE_TASKS,
        ("/ct:postpone-task winter-menu: a loyalty card for regular customers",),
        check_unlisted,
    ),
    Case(
        "postpone-then-work",
        TWO_PAGES,
        (
            "/ct:postpone-task winter-menu: the gift card page. The printer has not sent the prices yet.",
            "Now do what is left on the list.",
        ),
        check_then_work,
    ),
]
