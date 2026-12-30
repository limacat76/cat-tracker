# AGENTS.md and the README

## AGENTS.md

**Requirement.** `AGENTS.md` has two sections: "Before you change the behavior of a skill" and "Before you commit".

**Why.** It is a reminder to the implementer, and it has to arrive in time: a new eval case has to run and fail before the edit of the skill.

**Requirement.** "Before you change the behavior of a skill" sends the reader to `docs/architecture/EVALS.md`, which says which evals to run, how much they can cost, and when to stop and ask the user.

**Requirement.** `docs/EVALS.md` moves to `docs/architecture/EVALS.md`, with the same content.

**Requirement.** "Before you commit" applies to every change, also in `scripts/` and `evals/`. It asks for the unit tests and for the two Ruff commands.

**Requirement.** The README sections "Tests" and "Lint and format" move to `AGENTS.md` with all their content: the commands, the temporary home of the tests, `CAT_TRACKER_TODAY`, and the reason for the fixed version of Ruff.

**Why.** They are for who changes the plugin, and the README is for who uses it.

**Requirement.** Next to the Ruff commands, one sentence says that a new version of Ruff goes in a commit of its own, with the files that it formats again.

**Why.** A new version can change files that the work does not touch, and those changes would hide the real ones in the pull request.

**Requirement.** The two sections begin with the steps, and the details of the tests and of Ruff follow in "Before you commit":

````markdown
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
````

## README

**Requirement.** The README ends with the section "Contributing", in the place of "Tests" and "Lint and format":

```markdown
## Contributing

To change the plugin, read [AGENTS.md](AGENTS.md). Each pull request is checked against the rules in `.duck-flamingo/rules/`, with [Duck Flamingo](https://github.com/limacat76/duck-flamingo). The rules are plain text, so you can read them without the plugin.
```

**Requirement.** The whole section "Instructions for agents" is deleted, and "Contributing" follows "Skills".

**Why.** An agent that uses the plugin loads the skills, and they already contain what the section says:

| In the section | Where it is |
|---|---|
| Stay in the working directory, call each script by path | "Rules" in `skills/ct-mode/SKILL.md` |
| The example commands, `--context`, `--task`, and `--parent` | "Rules" and "From request to command" in `skills/ct-mode/SKILL.md`, and the skill of each command |
| The default working days, `--show`, and the project override | `skills/setup-cat-tracker/SKILL.md`, and "Choose working days" in `docs/usage.md` |
| The link to `docs/format.md` | The first part of the README |
| The link to `workday-format.md` | The end of `skills/ct-mode/SKILL.md` |

## The test of the links

**Requirement.** `test_links_between_texts_lead_somewhere`, in `tests/test_plugin.py`, also reads `AGENTS.md`.

**Why.** Today it reads the README, `docs/`, and `skills/`, so a broken link from `AGENTS.md` to `docs/architecture/EVALS.md` would go unnoticed.

**Requirement.** The same test reads `docs/` with its subdirectories: `DOCS.rglob("*.md")` in place of `DOCS.glob("*.md")`.

**Why.** `EVALS.md` has links to its own headings, and `glob` finds only the files directly in `docs/`.
