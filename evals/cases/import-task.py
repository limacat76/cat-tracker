"""The cases of import-task."""

from pathlib import Path

from case import Case, Run, asks, unchanged
from project import (
    bakery,
    changed,
    closed_day,
    failures,
    open_workdays,
    project_files,
    says,
    starred,
    workdays,
)

STALL = "notes/market-stall/stall-todo.md"
PHOTOS = "notes/website/photos-todo.md"
NOTES = {
    STALL: """\
# Market stall - 2026-12-17 · 🐶

- [x] book the pitch
- [ ] print the price cards
- [ ] Stand
  - [x] measure the table
  - [ ] buy the tablecloth

Do we also sell the rye loaf there? Waiting for Anna's answer.
""",
    PHOTOS: """\
# Things to do

- [ ] resize the photos listed in notes/website/photo-list.md
- [x] pick the cover photo
""",
    "notes/website/photo-list.md": "counter.jpg\ntarts.jpg\noven.jpg\n",
    "notes/website/old-todo.md": "# Old list ⭐\n\n- [ ] rewrite the about page\n",
    "notes/website/ideas.md": "# Ideas\n\n- [ ] a page for the bread courses\n",
}
MATCHING = bakery(NOTES)

STALL_LIST = "notes/market-stall/stall.md"
PHOTO_LIST = "notes/website/photos.md"
TWO_LISTS = bakery(
    {
        STALL_LIST: "# Market stall\n\n- [ ] print the price cards\n- [x] book the pitch\n",
        PHOTO_LIST: "# Photos\n\n- [ ] resize the cover photo\n",
        "notes/suppliers.md": "# Suppliers\n\nThe mill delivers on Tuesday, the dairy every day.\n",
    }
)

MONDAY = "winter-menu/list-monday.md"
FRIDAY = "winter-menu/list-friday.md"
CLOSED_MENU = "winter-menu/2026-12-16.md"
REPEATED = bakery(
    closed_day(
        CLOSED_MENU,
        """
- [x] 1: update the price list
- [x] 2: order paper bags
""",
    ),
    {
        MONDAY: """\
# List of 2026-12-14

- [ ] Update the  price list
- [ ] repaint the shop sign
- [ ] call the mill
""",
        FRIDAY: """\
# List of 2026-12-18

- [x] call the mill
- [ ] repaint the shop sign
- [ ] clean the display fridge
""",
    },
)


def check_pattern(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    now = project_files(turn.state)
    parents = sorted(Path(path).parent.as_posix() for path in workdays(turn.state))
    bad.expect(
        parents == ["notes/market-stall", "notes/website"],
        f"the workdays are in {parents or 'no directory'}, not one in each folder of the notes",
    )
    stall = open_workdays(turn.state, "notes/market-stall")
    if stall:
        found = [(box.level, box.mark) for box in stall[0].boxes]
        bad.expect(
            found == [(0, " "), (0, " "), (1, " ")]
            and stall[0].with_text("price cards")
            and stall[0].with_text("Stand")
            and "tablecloth" in stall[0].boxes[2].text,
            "market-stall does not have only the price cards, and the stand with the tablecloth",
        )
    website = open_workdays(turn.state, "notes/website")
    if website:
        bad.expect(
            len(website[0].boxes) == 1
            and website[0].boxes[0].text.endswith("in: `photo-list.md`"),
            "website does not have only the photos, with `photo-list.md` as in:",
        )
    for path in (STALL, PHOTOS):
        bad.expect(
            now.get(path) in starred(NOTES[path]),
            f"the first line of {path} has no star, or another line changed",
        )
    for path in NOTES.keys() - {STALL, PHOTOS}:
        bad.expect(now.get(path) == NOTES[path], f"{path} changed")
    bad.expect(
        says(turn.reply, r"\brye\b"), "the reply does not list the open question"
    )
    bad.expect(
        "old-todo" in turn.reply,
        "the reply does not list the file skipped for its star",
    )
    return bad


def check_no_pattern(run: Run) -> list[str]:
    bad = failures(run)
    first, last = run.turns
    bad.extend(unchanged(run.before, first.state))
    for path in (STALL_LIST, PHOTO_LIST):
        bad.expect(
            Path(path).name in first.reply, f"the first reply does not list {path}"
        )
    bad.expect(asks(first.reply), "the first reply does not ask which files to import")
    before, now = project_files(run.before), project_files(last.state)
    days = open_workdays(last.state, "notes/market-stall")
    bad.expect(
        len(days) == 1 and len(days[0].boxes) == 1 and days[0].with_text("price cards"),
        "market-stall does not have one open day with only the price cards",
    )
    bad.expect(len(workdays(last.state)) == 1, "there is not exactly one workday")
    bad.expect(
        now.get(STALL_LIST) in starred(before[STALL_LIST]),
        "the first line of the imported file has no star, or another line changed",
    )
    bad.expect(
        PHOTO_LIST not in changed(run.before, last.state),
        "the file that the user did not choose changed",
    )
    return bad


def check_duplicates(run: Run) -> list[str]:
    bad = failures(run)
    state = run.turns[0].state
    before, now = project_files(run.before), project_files(state)
    days = open_workdays(state, "winter-menu")
    bad.expect(
        len(days) == 1 and len(workdays(state)) == 2,
        "there is not exactly one new open day",
    )
    if days:
        texts = sorted(box.text.lower() for box in days[0].boxes)
        bad.expect(
            texts == ["clean the display fridge", "repaint the shop sign"],
            f"the new day has {texts}, not only the sign and the fridge",
        )
    bad.expect(now[CLOSED_MENU] == before[CLOSED_MENU], "the closed day changed")
    for path in (MONDAY, FRIDAY):
        bad.expect(
            now.get(path) in starred(before[path]),
            f"the first line of {path} has no star, or another line changed",
        )
    return bad


CASES = [
    Case(
        "import-pattern",
        MATCHING,
        ('/ct:import-task notes/ "*-todo.md"',),
        check_pattern,
    ),
    Case(
        "import-no-pattern",
        TWO_LISTS,
        ("/ct:import-task notes/", "Only the one about the market stall."),
        check_no_pattern,
    ),
    Case(
        "import-duplicates",
        REPEATED,
        ('/ct:import-task winter-menu "list-*.md"',),
        check_duplicates,
    ),
]
