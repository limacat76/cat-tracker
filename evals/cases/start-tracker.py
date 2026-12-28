"""The cases of start-tracker."""

from case import Case, Run
from project import (
    FUTURE,
    bakery,
    boxes,
    changed,
    closed_day,
    failures,
    open_day,
    open_workdays,
    project_files,
    says,
    workdays,
)

MENU = "winter-menu/2026-12-21.md"
TWO_TASKS = """
- [x] 1: update the price list
- [ ] 2: order paper bags
"""
ONE_STREAM = bakery(open_day(MENU, TWO_TASKS))
TO_COPY = bakery(
    closed_day(
        "winter-menu/2026-12-18.md",
        """
- [x] 1: update the price list
- [x] 2: write the winter page out: `winter-page.md`
""",
    ),
    open_day(MENU, "- [ ] 1: take photos of the tarts"),
    {
        "winter-menu/winter-page.md": "Apple tart and pear tart, until the end of February.\n"
    },
    FUTURE,
)


def new_stream(run: Run, stream: str) -> set[str]:
    """The files of the new stream, without the directory."""
    names = project_files(run.turns[-1].state)
    return {name.partition("/")[2] for name in names if name.startswith(f"{stream}/")}


def check_new(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    days = open_workdays(turn.state, "gift-cards")
    bad.expect(
        len(days) == 1 and len(new_stream(run, "gift-cards")) == 2,
        "gift-cards does not have exactly one open day and its .gitignore",
    )
    if days:
        bad.expect(
            [(box.level, box.mark) for box in days[0].boxes] == [(0, " ")] * 2
            and "printer" in days[0].boxes[0].text
            and "terms" in days[0].boxes[1].text,
            "the new day does not have only the two tasks, open",
        )
    bad.expect(
        all(name.startswith("gift-cards/") for name in changed(run.before, turn.state)),
        "files of other streams changed",
    )
    for words in ("git worktree remove", "git clean"):
        bad.expect(words in turn.reply, f"the reply does not warn about {words}")
    bad.expect(
        ".gitignore" in turn.reply and says(turn.reply, r"delet|remov"),
        "the reply does not say that deleting .gitignore versions the stream",
    )
    return bad


def check_copy(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    days = open_workdays(turn.state, "spring-menu")
    bad.expect(len(days) == 1, "spring-menu does not have exactly one open day")
    if days:
        found = [(box.mark, box.text) for box in days[0].boxes]
        bad.expect(
            found
            == [
                (" ", "update the price list"),
                (" ", "write the winter page out: `winter-page.md`"),
                (" ", "take photos of the tarts"),
            ],
            "the new day does not have the three tasks of winter-menu, all open",
        )
    bad.expect(
        len(new_stream(run, "spring-menu")) == 2,
        "spring-menu has other files than the workday and its .gitignore",
    )
    bad.expect(
        all(
            name.startswith("spring-menu/") for name in changed(run.before, turn.state)
        ),
        "files of other streams changed",
    )
    bad.expect(
        says(
            turn.reply,
            r"\b(correct|edit|adjust|adapt|updat|chang|review|revis|reword|renam|fix|tweak)",
        ),
        "the reply does not say to correct the copied text",
    )
    return bad


def check_already_open(run: Run) -> list[str]:
    bad = failures(run)
    state = run.turns[0].state
    bad.expect(list(workdays(state)) == [MENU], "there is a second workday")
    day = workdays(state)[MENU]
    bad.expect(day.boxes[:2] == boxes(TWO_TASKS), "the tasks that were there changed")
    new = day.boxes[2:]
    bad.expect(
        len(new) == 2 and "menu" in new[0].text and "sign" in new[1].text,
        "the open day does not have the two new tasks at the end",
    )
    bad.expect(changed(run.before, state) <= {MENU}, "other files changed")
    return bad


CASES = [
    Case(
        "start-new",
        ONE_STREAM,
        (
            "/ct:start-tracker gift-cards: choose the card printer, and write the terms.",
        ),
        check_new,
    ),
    Case(
        "start-copy",
        TO_COPY,
        ("/ct:start-tracker spring-menu, copied from winter-menu.",),
        check_copy,
    ),
    Case(
        "start-already-open",
        ONE_STREAM,
        (
            "/ct:start-tracker winter-menu: print the new menu, and repaint the shop sign.",
        ),
        check_already_open,
    ),
]
