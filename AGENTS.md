# Working on the plugin

## Before you change the behavior of a skill

Read [docs/architecture/EVALS.md](docs/architecture/EVALS.md) before you edit the skill or start a session. It says which evals to run, how much they can cost, and when to stop and ask the user. The new case comes first: it has to fail before the edit.

## Before you commit

Do this for every change, from the repository root:

```text
python3 -m unittest discover -s tests
uvx ruff@0.17.8 check .
uvx ruff@0.17.8 format .
```

### The tests

Each test runs the scripts with a temporary home and a temporary working directory. The suite does not read this project's setup file or the developer's user setup. A test that checks a project override writes that override in its own temporary directory.

`CAT_TRACKER_TODAY`, in the form `YYYY-MM-DD`, replaces the date of today in the scripts. Only the tests and `scripts/verify-examples.py` use it.

### Ruff

Ruff runs through `uvx`, at a fixed version, because the default rules change between versions. A new version of Ruff goes in a commit of its own, with the files that it formats again.
