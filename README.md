# Cat-Tracker

Lightweight task tracking for textual harnesses.

Cat-Tracker keeps a directory for each stream of work. A stream holds tasks and sub-tasks, split by day.

The preferred usage is to either ask your agent or call a skill directly. Skills run a Python 3 scripts that take care of keeping the tracker files consistent.

Of course, python 3 is required.

You can find how to use Cat-Tracker in [docs/usage.md](docs/usage.md), while the file format is in [docs/format.md](docs/format.md).

## Installing from Claude Code

```text
/plugin install cat-tracker --marketplace limacat76/cat-tracker
```

## Installing from Grok Build

This repository is already a plugin. Install it from GitHub:

```text
grok plugin install limacat76/cat-tracker --trust
```

Without `--trust`, Grok shows the source and stops. Skills stay inactive until you confirm.

After the install, press `r` in the Plugins tab, or start a new session. The skills appear in the `/` menu, for example `/start-tracker` and `/add-task`. If a name is ambiguous, use the qualified form, for example `/cat-tracker:start-tracker`.

Python 3 must already be present. The plugin copies both files and scripts.

A marketplace is optional for a single plugin. Grok reads `.claude-plugin/marketplace.json`. To add the catalog and install by name:

```text
grok plugin marketplace add limacat76/cat-tracker
grok plugin install cat-tracker --trust
```

## Skills

- `setup-cat-tracker` writes the working-day setup.
- `find-open-days` lists streams with an open day and suggests a merge.
- `close-day` closes one day and moves unfinished checkboxes.
- `postpone-task` records work that leaves the current stream.
- `add-task` adds tasks to a workday.
- `start-tracker` creates a stream with one workday.

`merge-days`, `check-task`, `add-out`, and `move-task` are scripts. They are not user skills.

## Instructions for agents

Stay in the working directory. Call each script by path. Do not change into a skill directory.

Examples:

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

The stream layout is in [docs/format.md](docs/format.md). The workday format for agents is in each skill under `references/workday-format.md`.

## Tests

From the repository root:

```text
python3 -m unittest discover -s tests
```

Each test runs the scripts with a temporary home and a temporary working directory. The suite does not read this project's setup file or the developer's user setup. A test that checks a project override writes that override in its own temporary directory.