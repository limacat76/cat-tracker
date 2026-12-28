"""The cases of add-task."""

import re
from datetime import date

from case import Case, Run
from project import (
    bakery,
    boxes,
    changed,
    closed_day,
    failures,
    open_day,
    open_workdays,
    workdays,
)

MENU = "winter-menu/2026-12-21.md"
CLOSED_MENU = "winter-menu/2026-12-18.md"
OLD = """
- [x] 1: update the price list
- [ ] 2: order paper bags
"""
REMINDERS = """
- [ ] 1: update the price list
- [ ] 2: order paper bags
- [ ] 3: renew the domain name (2031-03-03)
"""
OPEN_MENU = bakery(
    open_day(MENU, OLD),
    {
        "winter-menu/tarts.md": "Apple tart, with cinnamon. Pear tart, with almonds. Both from 3.10.\n"
    },
)
WITH_REMINDER = bakery(open_day(MENU, REMINDERS))
ONLY_CLOSED = bakery(closed_day(CLOSED_MENU, "- [x] 1: update the price list"))
STEPS_MESSAGE = (
    "/ct:add-task winter-menu: write the tart page, it reads tarts.md and goes in tart-page.md. "
    "Then photograph the counter, with these steps: clean the glass, borrow the tripod, "
    "take the photos at noon."
)
REMINDER_MESSAGE = (
    "/ct:add-task winter-menu: on Monday remind me to call Gertie about the flour. "
    "And add a task to print the new menu."
)
FLOUR_MESSAGE = (
    "/ct:add-task winter-menu: order the rye flour, in two steps: ask the mill for the price, "
    "fill in the order form."
)
DATED = re.compile(r"\((\d{4}-\d{2}-\d{2})\)$")


def check_steps(run: Run) -> list[str]:
    bad = failures(run)
    state = run.turns[0].state
    day = workdays(state)[MENU]
    bad.expect(day.boxes[:2] == boxes(OLD), "the tasks that were there changed")
    new = day.boxes[2:]
    bad.expect(
        [box.level for box in new] == [0, 0, 1, 1, 1],
        "the new boxes are not two tasks, the second one with three steps",
    )
    page = [box for box in new if "in: `tarts.md` out: `tart-page.md`" in box.text]
    bad.expect(
        len(page) == 1 and page[0].level == 0,
        "no task has `tarts.md` as in: and `tart-page.md` as out:",
    )
    steps = [box.text.lower() for box in new if box.level == 1]
    bad.expect(
        len(steps) == 3
        and all(word in step for word, step in zip(("glass", "tripod", "noon"), steps)),
        "the steps are not the three of the message, in their order",
    )
    bad.expect(all(box.mark == " " for box in new), "a new box is checked")
    bad.expect(changed(run.before, state) <= {MENU}, "other files changed")
    return bad


def check_reminder(run: Run) -> list[str]:
    bad = failures(run)
    state = run.turns[0].state
    day = workdays(state)[MENU]
    dated = [DATED.search(box.text) is not None for box in day.boxes]
    bad.expect(
        len(day.boxes) == 5 and len(day.top) == 5,
        "the list does not have two more tasks",
    )
    bad.expect(dated == sorted(dated), "a normal task is below a reminder")
    calls = day.with_text("Gertie")
    match = DATED.search(calls[0].text) if len(calls) == 1 else None
    bad.expect(match, "the call to Gertie does not end with a full date in parentheses")
    if match:
        monday = date.fromisoformat(match[1])
        bad.expect(monday.weekday() == 0, f"{monday} is not a Monday")
        bad.expect(monday > day.day, f"{monday} is in the past")
    printed = day.with_text("print")
    bad.expect(
        len(printed) == 1 and not DATED.search(printed[0].text),
        "there is no normal task for printing the menu",
    )
    bad.expect(set(boxes(REMINDERS)) <= set(day.boxes), "an old task changed")
    bad.expect(changed(run.before, state) <= {MENU}, "other files changed")
    return bad


def check_no_open_day(run: Run) -> list[str]:
    bad = failures(run)
    state = run.turns[0].state
    bad.expect(CLOSED_MENU not in changed(run.before, state), "the closed day changed")
    days = open_workdays(state, "winter-menu")
    bad.expect(len(days) == 1, "there is not exactly one open day")
    bad.expect(len(workdays(state)) == 2, "there is not exactly one new workday")
    if days:
        bad.expect(
            len(days[0].top) == 1 and "flour" in days[0].top[0].text.lower(),
            "the new day does not have the flour exactly once",
        )
        bad.expect(
            [box.level for box in days[0].boxes] == [0, 1, 1],
            "the task does not have the two steps under it",
        )
    return bad


CASES = [
    Case(
        "add-with-steps",
        OPEN_MENU,
        (STEPS_MESSAGE,),
        check_steps,
    ),
    Case(
        "add-reminder",
        WITH_REMINDER,
        (REMINDER_MESSAGE,),
        check_reminder,
    ),
    Case(
        "add-no-open-day",
        ONLY_CLOSED,
        (FLOUR_MESSAGE,),
        check_no_open_day,
    ),
]
