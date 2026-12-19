# Cat-Tracker

Lightweight task tracking for text harnesses. The user calls a skill. The skill runs a Python 3 script. The script reads and writes the tracker files.

Python 3 is required.

Design notes stay in [dev-request](dev-request/README.md).

## Skills

- `setup-cat-tracker` writes the working-day setup.
- `find-open-days` lists streams with an open day and suggests a merge.
- `close-day` closes one day and moves unfinished checkboxes.
- `postpone-task` records work that leaves the current stream.
- `add-task` adds tasks to a workday.
- `start-tracker` creates a stream with one workday.

`merge-days`, `check-task`, `add-out`, and `move-task` are scripts. They are not user skills.

## Scripts

Stay in the working directory. Call each script by path. Do not change into a skill directory.

```text
python3 scripts/start-tracker --context JIRA-910623 --day 2026-12-18 --text "review bozza.md" --out bozza.md
python3 scripts/add-task --workday JIRA-910623/2026-12-18.md --text "next task"
python3 scripts/add-task --workday JIRA-910623/2026-12-18.md --text "build first" --parent 1 --at 4
python3 scripts/move-task --workday JIRA-910623/2026-12-18.md --task 3 --at 1
python3 scripts/close-day --context JIRA-910623 --day 2026-12-18
python3 scripts/find-open-days --path .
python3 scripts/merge-days --context JIRA-910623
python3 scripts/postpone-task --context JIRA-910623 --text "later work"
python3 scripts/check-task --workday JIRA-910623/2026-12-18.md --task 1
python3 scripts/add-out --workday JIRA-910623/2026-12-18.md --task 1 --out notes.md
python3 scripts/setup-cat-tracker --show
```

`--context` is a stream directory path, or a slug when that directory is unambiguous.

Without a setup file, working days are Monday to Friday. See `setup-cat-tracker`.

`setup-cat-tracker --show` prints the active days and the file they come from, or `default`. A project override in the working directory wins over the user file. Writing the user file while that override exists still writes the user file and warns that the override still wins.

## Stream layout

```text
<slug>/
  YYYY-MM-DD.md
  future-activities.md
  future-activities/
```

The workday format is in each skill under `references/workday-format.md`.
