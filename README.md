# Cat-Tracker

Lightweight task tracking for textual harnesses.

Cat-Tracker keeps a directory for each stream of work. A stream holds tasks and sub-tasks, split by day.

The preferred usage is to either ask your agent or call a skill directly. The skills run Python scripts that keep the tracker files consistent.

Python 3.10 or later is required.

You can find how to use Cat-Tracker in [docs/usage.md](docs/usage.md), while the file format is in [docs/format.md](docs/format.md).

## Installing from Claude Code

```text
/plugin install ct --marketplace limacat76/cat-tracker
```

## Installing from Grok Build

This repository is already a plugin. Install it from GitHub:

```text
grok plugin install limacat76/cat-tracker --trust
```

Without `--trust`, Grok shows the source and stops. Skills stay inactive until you confirm.

After the install, press `r` in the Plugins tab, or start a new session. The `/` menu shows the skill names without a prefix, for example `/ct-mode` and `/add-task`. Grok Build adds the prefix only when a name is ambiguous, for example `/ct:add-task`.

If you installed the plugin when it was called `cat-tracker`, remove it before you install `ct`:

```text
grok plugin uninstall cat-tracker
```

Python 3.10 or later must already be present. The plugin copies both files and scripts.

A marketplace is optional for a single plugin. Grok reads `.claude-plugin/marketplace.json`. To add the catalog and install by name:

```text
grok plugin marketplace add limacat76/cat-tracker
grok plugin install ct --trust
```

## Skills

In Claude Code the commands have the prefix `ct:`, for example `/ct:ct-mode`.

- `ct-mode` works on your streams for the rest of the chat. It also holds the rules that the other skills share.
- `setup-cat-tracker` writes the working-day setup.
- `find-open-days` lists streams with an open day and suggests a merge.
- `close-day` closes one day and moves unfinished checkboxes.
- `postpone-task` records work that leaves the current stream.
- `add-task` adds tasks to a workday.
- `run-task` runs one task of a workday.
- `import-task` imports tasks from files written in free form.
- `start-tracker` creates a stream with one workday.

`merge-days.py`, `check-task.py`, `add-in.py`, `add-out.py`, `move-task.py`, and `show-tasks.py` are scripts without a skill. `ct-mode` tells the agent when to run them.

## Instructions for agents

Stay in the working directory. Call each script by path. Do not change into a skill directory.

Examples:

```text
python3 scripts/start-tracker.py --context JIRA-910623 --day 2026-12-18 --text "review bozza.md" --out bozza.md
python3 scripts/add-task.py --workday JIRA-910623/2026-12-18.md --text "next task"
python3 scripts/add-task.py --workday JIRA-910623/2026-12-18.md --text "wash the hippo" --done --text "walk the goldfish"
python3 scripts/add-task.py --workday JIRA-910623/2026-12-18.md --text "build first" --parent 1 --at 4
python3 scripts/move-task.py --workday JIRA-910623/2026-12-18.md --task 3 --at 1
python3 scripts/close-day.py --context JIRA-910623 --day 2026-12-18
python3 scripts/find-open-days.py --path .
python3 scripts/merge-days.py --context JIRA-910623
python3 scripts/postpone-task.py --context JIRA-910623 --text "later work"
python3 scripts/check-task.py --workday JIRA-910623/2026-12-18.md --task 1
python3 scripts/check-task.py --workday JIRA-910623/2026-12-18.md --task 1 --reopen
python3 scripts/show-tasks.py --workday JIRA-910623/2026-12-18.md
python3 scripts/add-in.py --workday JIRA-910623/2026-12-18.md --task 1 --in formula.md
python3 scripts/add-out.py --workday JIRA-910623/2026-12-18.md --task 1 --out notes.md
python3 scripts/setup-cat-tracker.py --show
```

`--context` is a stream directory path, or a slug when that directory is unambiguous. `--task` and `--parent` take the number written in front of the task.

Without a setup file, working days are Monday to Friday. See `setup-cat-tracker.py`.

`setup-cat-tracker.py --show` prints the active days and the file they come from, or `default`. A project override in the working directory wins over the user file. Writing the user file while that override exists still writes the user file and warns that the override still wins.

The stream layout is in [docs/format.md](docs/format.md). The workday format for agents is in [skills/ct-mode/references/workday-format.md](skills/ct-mode/references/workday-format.md).

## Tests

From the repository root:

```text
python3 -m unittest discover -s tests
```

Each test runs the scripts with a temporary home and a temporary working directory. The suite does not read this project's setup file or the developer's user setup. A test that checks a project override writes that override in its own temporary directory.

`CAT_TRACKER_TODAY`, in the form `YYYY-MM-DD`, replaces the date of today in the scripts. Only the tests and `scripts/verify-examples.py` use it.

## Lint and format

Ruff runs through `uvx`, at a fixed version, because the default rules change between versions. From the repository root:

```text
uvx ruff@0.17.8 check .
uvx ruff@0.17.8 format .
```
