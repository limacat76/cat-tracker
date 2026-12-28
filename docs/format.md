# Workday format

Python scripts create and update these files. The format below is what those scripts read and write. People and agents can still read the files as plain text.

How to use Cat-Tracker is in [usage.md](usage.md).

## Stream layout

Each stream is a directory named with the stream slug.

```text
<slug>/
  .gitignore
  YYYY-MM-DD.md
  future-activities.md
  future-activities/
```

`start-tracker.py` writes `.gitignore` when it creates the directory. The file contains `*`, so git ignores the whole stream. Delete it to version the stream.

A workday file is named `YYYY-MM-DD.md` and lives in that stream directory.

`--context` is the stream directory path, or the slug when that directory is unambiguous.

Paths on a task line are relative to the stream directory unless they are absolute.

## File shape

The first line is the headline. Then come the checkboxes. The file ends with a short reminder for agents, in English.

Do not put results, execution notes, HTML comments, or a manual in the workday.

Open day:

```markdown
JIRA-910623 - 2026-12-18 - 😺

- [ ] compute the square root of -2 in: `formula.md` out: `result.md` `notes.md`
- [ ] review `draft.md` out: `draft.md`

## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`. If present, read the skill file `references/workday-format.md`.
```

Closed day:

```markdown
JIRA-910623 - 2026-12-18 - ⭐️

- [x] compute the square root of -2 in: `formula.md` out: `result.md` `notes.md`

## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`. If present, read the skill file `references/workday-format.md`.
```

After the first task is done, the day is still open. The headline keeps the cat icon. The reminder stays at the bottom.

Scripts write the reminder when they create the file. Do not edit the reminder.

The `ct-mode` skill file `references/workday-format.md` holds the same format for the agent. The workday does not repeat that manual.

## Headline

The first line is `<slug> - <YYYY-MM-DD> - <icon>`.

- `😺` means the day is open.
- `⭐️` means the day is closed.

## Checkboxes

Each task is one checkbox line.

```markdown
- [ ] <short text> in: `<path>` `<path>` out: `<path>` `<path>`
```

| Mark | Meaning |
| --- | --- |
| `- [ ]` | Open. Still to do. |
| `- [x]` | Done. |
| `- [-]` | Tree parent left on a closed day. Do not execute it. |

`- [-]` is a dash in place of the X. It is not a task to run.

Other marks, such as `- [~]`, struck text, or notes under the line, are not part of this format.

## Task line

- `<short text>` is the short task description. It can be in any language.
- `in:` lists zero or more input files. Omit it when there are no inputs.
- `out:` lists zero or more files that belong to the workday and to the current stream. Omit it when there are no such files.
- A line with neither marker is valid. A task can have no files.
- Paths sit in backticks.
- A space after `in:` or `out:` is optional. Commas between paths are optional. These lists name the same files: `in:`a.md`,`quack.mp3`` and `in: `a.md`, `quack.mp3``. The older form `in: `a.md` `quack.mp3`` names the same files too.
- Scripts write a space after `in:` and after `out:`, and they write no commas between paths.
- Put nothing else on the line. No result, no worker name. The only date is the date of a reminder.

`out:` holds results, analyses, and other notes for this stream. A question, a document request, or an analysis that does not become product code can be an `out:` file. On stream `amici-animali`, `report_lavaggio_ippopotamo.md` is a valid `out:`. A verification report for the stream is a valid `out:` too.

A file that becomes part of a codebase is not an `out:`. Commit that file in the codebase. Do not put `../docs/usage.md` or `../docs/format.md` on `out:` when those files are the product of the task.

`add-task.py` writes a line in this shape. Example:

```text
python3 scripts/add-task.py --workday JIRA-910623/2026-12-18.md --text "the cabbage climb" --in descent.md --out cabbages.md road.md
```

Result:

```markdown
- [ ] the cabbage climb in: `descent.md` out: `cabbages.md` `road.md`
```

Without `--at`, `add-task.py` appends. `--at <n>` inserts at a 1-based position among siblings. Without `--parent`, siblings are the top level. With `--parent`, siblings are that parent's children. Several `--text` values with `--at` enter in order, starting at `--at`. An `--at` past the end is refused. `--at` equal to the sibling count plus one is the same as append.

`--done` after a `--text` writes that task as `- [x]`. It applies only to the `--text` before it. `start-tracker.py` accepts it too.

```text
python3 scripts/add-task.py --workday JIRA-910623/2026-12-28.md --text "wash the hippo" --done --text "walk the goldfish"
```

```markdown
- [x] wash the hippo
- [ ] walk the goldfish
```

`add-task.py` refuses to write to a closed day.

`move-task.py` moves a task that is already written. It is not a user skill. `--task` is the 1-based number in file order. `--at` and `--parent` use the same model as `add-task.py`. The script removes the task, then inserts it. Children move with the task.

## Reminders

A reminder is a top-level task with a full date in parentheses at the end of its text. Reminders are the last tasks of the list. The agent does not do a reminder before its date.

```markdown
- [ ] wash the hippo
- [ ] call Gertie (2027-01-04)
```

## Trees

Each level indents with two spaces.

```markdown
- [ ] write the chapter out: `chapter.md`
  - [ ] collect sources out: `sources.md`
    - [ ] search the papers out: `papers.md`
  - [ ] draft the text in: `sources.md` out: `chapter.md`
```

A child is a checkbox. It can have its own `in:`, `out:`, and children.

When `close-day.py` closes a day, it looks at each node that has children:

- Every descendant is done. The node stays on the closed day. If it was `- [ ]`, it becomes `- [x]`.
- No descendant is done. The whole subtree moves. That node does not stay on the closed day.
- Some descendants are done and some are not. The closed day keeps the node as `- [-]`, with only the finished descendants and the intermediate nodes needed to hold them. The destination gets the node as `- [ ]` with only the unfinished steps.

## What an agent reads

When it runs a task, the agent reads:

- the current workday
- the headline, for context, date, and whether the day is open
- the reminder at the bottom
- that task line, and child steps if the task is a tree
- the files named in `in:` on that line, or on the steps it runs
- `references/workday-format.md` in the `ct-mode` skill, if the reminder or the skill asks for it

It does not read `future-activities.md` or `future-activities/` during current work. It does not read another task's `out:` files unless this task lists them as `in:`.

## What an agent writes

The agent writes stream results only to the `out:` files. If a stream result has no `out:`, the agent proposes a file name and adds it with `scripts/add-out.py`. If the task changes the codebase, the agent edits those files and leaves them off `out:`. The agent checks a finished checkbox with `scripts/check-task.py`. The agent moves a written task with `scripts/move-task.py`. `--task` is the 1-based checkbox number in file order. Re-read that numbered list before `check-task.py`, `add-out.py`, `add-task.py`, or `move-task.py`.

The agent does not edit the workday by hand. The user may check, add, or reorder by hand. If the current task is already checked, the agent notes that in the final report and does not ask. If the user reordered the list, the agent re-reads the numbers and does the best possible work.

If an `in:` file is missing, leave the checkbox open. Write the problem in the observations `out:` file when the line names one. Do not write the error on the workday.

## What does not go in the workday

Results, comments, times, and log links stay out. If the task produces observations, those go in the `out:` file named on the line.

The reminder does not carry results, times, or the state of other tasks. It does not list the skills. It does not explain the format.
