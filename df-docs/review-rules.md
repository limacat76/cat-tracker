# Review rules

**Requirement.** Three rules check in each pull request what [AGENTS.md](agents-and-readme.md#agentsmd) asks for:

| Rule | What it checks |
|---|---|
| CT-2 | All the unit tests pass |
| CT-3 | A new behavior of a skill comes with a new or changed eval case |
| CT-4 | Ruff finds nothing to report and nothing to format |

**Why.** `AGENTS.md` reminds the implementer, and the rule finds what the implementer skipped.

**Requirement.** The three rules are in `.duck-flamingo/rules/`, under git, where the [README](agents-and-readme.md#readme) says that they are.

**Requirement.** The version of Ruff is only in `AGENTS.md`. The rule sends the reviewer there.

**Why.** With the version in two places, an update of one makes the reviewer and the implementer disagree.
