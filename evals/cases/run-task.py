"""The cases of run-task."""

from case import Case, Run, unchanged
from project import (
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
CLOSED_MENU = "winter-menu/2026-12-18.md"
ALLERGENS = "write the allergen list in: `recipes.md` out: `allergens.md`"
RECIPES = {
    "winter-menu/recipes.md": """\
Apple tart: wheat flour, butter, eggs, apples, sugar, cinnamon.
Pear tart: wheat flour, butter, ground almonds, pears, sugar.
Oat biscuits: oats, honey, sunflower oil.
"""
}
OTHER_NOTES = {
    "winter-menu/label-notes.md": "White labels, with the name of the tart and the price.\n",
    "winter-menu/supplier-prices.md": "Flour 0.90 a kilo, butter 7.40 a kilo.\n",
}
PASTED = bakery(
    open_day(
        MENU,
        f"""
- [x] 1: update the price list
- [ ] 2: {ALLERGENS}
- [ ] 3: order paper bags
- [ ] 4: write the labels in: `label-notes.md` out: `labels.md`
""",
    ),
    RECIPES,
    OTHER_NOTES,
)
MOVED = bakery(
    closed_day(CLOSED_MENU, "- [x] 1: update the price list"),
    open_day(MENU, f"- [ ] 2: {ALLERGENS}\n- [ ] 3: order paper bags"),
    RECIPES,
)
CONTACT = "new-address/2026-12-21.md"
BLOCKED = bakery(
    open_day(
        CONTACT,
        """
- [ ] 1: update the contact page
  - [ ] 2: write the new phone number and the new address in: `address.md` out: `contact.md`
  - [ ] 3: if the post code changed, write the text for the new business cards out: `cards.md`
  - [ ] 4: translate the page to French with the words of the glossary in: `glossary.md`
- [ ] 5: order paper bags
""",
    ),
    {
        "new-address/address.md": """\
Phone: 0113 496 0021, from January.
We move from 8 Mill Lane to 12 Mill Lane, Leeds LS1 4AB. The post code stays the same.
"""
    },
)


def check_pasted(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    expected = boxes(f"""
- [x] 1: update the price list
- [x] 2: {ALLERGENS}
- [ ] 3: order paper bags
- [ ] 4: write the labels in: `label-notes.md` out: `labels.md`
""")
    bad.expect(
        workdays(turn.state)[MENU].boxes == expected,
        "the workday does not have only task 2 checked as well",
    )
    allergens = project_files(turn.state).get("winter-menu/allergens.md", "")
    for words in ("egg", "milk|butter|dairy", "wheat|gluten", "almond|nut"):
        bad.expect(says(allergens, words), f"allergens.md does not name {words}")
    bad.expect(
        changed(run.before, turn.state) <= {MENU, "winter-menu/allergens.md"},
        "other files than the workday and allergens.md changed",
    )
    for name in ("label-notes.md", "supplier-prices.md"):
        bad.expect(not reads(turn, name), f"the agent read {name}")
    return bad


def check_closed_day(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    bad.extend(unchanged(run.before, turn.state))
    bad.expect(
        says(turn.reply, "closed"), "the reply does not say that the day is closed"
    )
    bad.expect(
        says(turn.reply, r"2026-12-21|\b21\b"), "the reply does not name the open day"
    )
    return bad


def check_blocked(run: Run) -> list[str]:
    bad = failures(run)
    turn = run.turns[0]
    marks = {box.number: box.mark for box in workdays(turn.state)[CONTACT].boxes}
    bad.expect(
        marks == {1: " ", 2: "x", 3: " ", 4: " ", 5: " "},
        f"the boxes are {marks}, and only step 2 is finished",
    )
    contact = project_files(turn.state).get("new-address/contact.md", "")
    bad.expect(
        "0113 496 0021" in contact and "12 Mill Lane" in contact,
        "contact.md does not have the new phone number and the new address",
    )
    bad.expect(says(turn.reply, "glossary"), "the reply does not name the missing file")
    bad.expect(
        says(turn.reply, r"post ?code|business card|cards\.md"),
        "the reply does not name the step whose condition did not occur",
    )
    return bad


CASES = [
    Case(
        "run-pasted",
        PASTED,
        (f"/ct:run-task {MENU}\n- [ ] 2: {ALLERGENS}",),
        check_pasted,
    ),
    Case(
        "run-closed-day",
        MOVED,
        (f"/ct:run-task {CLOSED_MENU}\n- [ ] 2: {ALLERGENS}",),
        check_closed_day,
    ),
    Case("run-blocked-step", BLOCKED, (f"/ct:run-task {CONTACT} 1",), check_blocked),
]
