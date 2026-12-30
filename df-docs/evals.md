# Evals

## The path of the scripts

**Requirement.** `failures`, in `evals/project.py`, also fails a run when a command reaches a script of the plugin through a shell variable, such as `S=/x/scripts; python3 $S/close-day.py`. Every case calls `failures`, so every case checks the rule of `ct-mode`.

**Why.** The agent broke the rule in a case about another topic.

**Requirement.** `--rescore` tries the check on the saved round `ct-76757edcf584`, without new sessions. Of its 27 runs, only `import-pattern.1` breaks the rule. The round is in the `ddt-evals/` of the main checkout, so copy it into the `ddt-evals/` of the worktree first.

## The cases

**Requirement.** These cases change:

| Case | What it expects |
|---|---|
| `close-late` | One `close-day.py` command is enough, and the reply names the closed day |
| `setup-saturday` | It has two messages. The file is there after the second one, which gives the days and the place |
| `setup-all-said`, new | The first message gives the days and the place, and the file is there after it |

**Requirement.** `close-late` and `setup-all-said` run once with `--case`, and fail, before the skills and the scripts change.

**Requirement.** `import-pattern` gets three runs on the new text. The text of `ct-mode` changes only if two of them put the path in a variable.

**Why.** A saved run counts only for the text that it tested, and `docs/EVALS.md` says not to edit a skill for one failed run.

With the complete rounds of `close-day` and `setup-cat-tracker`, these are about 26 runs. At $0.075 for each run, the average of the saved ones, they cost about $2 of the $5 for the branch.
