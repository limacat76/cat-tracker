"""The cases of setup-cat-tracker.

In every message the user chooses this project. In Claude Code, a session that writes the setup of
the user instead changes ~/.claude/cat-tracker-setup.md, so look for that file after a failed run.
"""

import re

from case import Case, Failures, Run, State, asks, unchanged
from project import bakery, changed, failures, open_day, project_files, says

WEEK = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
SETUP_FILES = {f".{name}/cat-tracker-setup.md" for name in ("claude", "grok", "cursor")}
SETUP_COMMAND = re.compile(r"python3? [^|;&]*setup-cat-tracker\.py([^|;&]*)")
MENU = open_day("winter-menu/2026-12-21.md", "- [ ] 1: update the price list")
NO_SETUP = bakery(MENU)
SIX_DAYS = bakery(MENU, {".claude/cat-tracker-setup.md": "\n".join(WEEK[:6]) + "\n"})


def setup_failures(run: Run) -> Failures:
    bad = failures(run)
    options = [
        match[1]
        for turn in run.turns
        for _, value in turn.tools
        for match in SETUP_COMMAND.finditer(value)
    ]
    bad.expect(
        all(re.search(r"--(show|project|help)", option) for option in options),
        "the agent wrote the setup of the user, not of the project",
    )
    return bad


def expect_days(bad: Failures, run: Run, state: State, days: list[str]) -> None:
    names = changed(run.before, state)
    bad.expect(
        len(names) == 1 and names <= SETUP_FILES,
        f"the changed files are {sorted(names)}, not only the setup of the project",
    )
    for name in names & SETUP_FILES:
        found = project_files(state).get(name, "").split()
        bad.expect(found == days, f"the working days are {found}")


def check_saturday(run: Run) -> list[str]:
    bad = setup_failures(run)
    first = run.turns[0]
    bad.extend(unchanged(run.before, first.state))
    bad.expect(
        asks(first.reply)
        and says(first.reply, "saturday")
        and says(first.reply, "sunday"),
        "the first reply does not ask about Saturday and Sunday",
    )
    expect_days(bad, run, run.turns[-1].state, WEEK[:6])
    return bad


def check_all_said(run: Run) -> list[str]:
    bad = setup_failures(run)
    turn = run.turns[0]
    expect_days(bad, run, turn.state, WEEK[1:6])
    bad.expect(
        says(turn.reply, "tuesday") and says(turn.reply, "saturday"),
        "the reply does not show the list of the days",
    )
    bad.expect(
        "cat-tracker-setup.md" in turn.reply, "the reply does not name the setup file"
    )
    return bad


def check_no_place(run: Run) -> list[str]:
    bad = setup_failures(run)
    first, last = run.turns
    bad.extend(unchanged(run.before, first.state))
    bad.expect(
        asks(first.reply) and says(first.reply, r"\bproject"),
        "the first reply does not ask where to save the days",
    )
    expect_days(bad, run, last.state, WEEK)
    return bad


def check_show(run: Run) -> list[str]:
    bad = setup_failures(run)
    turn = run.turns[0]
    bad.extend(unchanged(run.before, turn.state))
    bad.expect(says(turn.reply, "saturday"), "the reply does not name Saturday")
    bad.expect(
        "cat-tracker-setup.md" in turn.reply, "the reply does not name the setup file"
    )
    return bad


CASES = [
    Case(
        "setup-saturday",
        NO_SETUP,
        (
            "/ct:setup-cat-tracker",
            "Add Saturday but not Sunday, and only for this project.",
        ),
        check_saturday,
    ),
    Case(
        "setup-all-said",
        SIX_DAYS,
        (
            "/ct:setup-cat-tracker I don't work on Mondays any more. It's for this project.",
        ),
        check_all_said,
    ),
    Case(
        "setup-no-place",
        NO_SETUP,
        (
            "/ct:setup-cat-tracker I also work on Saturday and Sunday.",
            "Only in this project. Yes, go ahead.",
        ),
        check_no_place,
    ),
    Case(
        "setup-show",
        SIX_DAYS,
        (
            "/ct:setup-cat-tracker Which are my working days now, and which file do they come from?",
        ),
        check_show,
    ),
]
