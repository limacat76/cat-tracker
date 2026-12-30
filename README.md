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
- `close-day` closes today, or the days left open before it, and moves unfinished checkboxes.
- `postpone-task` records work that leaves the current stream.
- `add-task` adds tasks to a workday.
- `run-task` runs one task of a workday.
- `import-task` imports tasks from files written in free form.
- `start-tracker` creates a stream with one workday.

`merge-days.py`, `check-task.py`, `add-in.py`, `add-out.py`, `move-task.py`, and `show-tasks.py` are scripts without a skill. `ct-mode` tells the agent when to run them.

## Contributing

To change the plugin, read [AGENTS.md](AGENTS.md). Each pull request is checked against the rules in `.duck-flamingo/rules/`, with [Duck Flamingo](https://github.com/limacat76/duck-flamingo). The rules are plain text, so you can read them without the plugin.
