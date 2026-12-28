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

- [ ] 1: compute the square root of -2 in: `formula.md` out: `result.md` `notes.md`
- [ ] 2: review `draft.md` out: `draft.md`

## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Before you start the task, use the skill `ct:ct-mode`, if it is available.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`.
```

Closed day:

```markdown
JIRA-910623 - 2026-12-18 - ⭐️

- [x] 1: compute the square root of -2 in: `formula.md` out: `result.md` `notes.md`

## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Before you start the task, use the skill `ct:ct-mode`, if it is available.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`.
```

After the first task is done, the day is still open. The headline keeps the cat icon. The reminder stays at the bottom.

Scripts write the reminder when they create the file. Do not edit the reminder. Scripts keep the reminder that an existing workday has, even when it comes from an older version.

The `ct-mode` skill file `references/workday-format.md` holds the same format for the agent. The workday does not repeat that manual.

## Headline

The first line is `<slug> - <YYYY-MM-DD> - <icon>`.

- `😺` means the day is open.
- `⭐️` means the day is closed.

## Checkboxes

Each task is one checkbox line.

```markdown
- [ ] <number>: <short text> in: `<path>` `<path>` out: `<path>` `<path>`
```

| Mark | Meaning |
| --- | --- |
| `- [ ]` | Open. Still to do. |
| `- [x]` | Done. |
| `- [-]` | Tree parent left on a closed day. Do not execute it. |

`- [-]` is a dash in place of the X. It is not a task to run.

Other marks, such as `- [~]`, struck text, or notes under the line, are not part of this format.

## Numbers

Scripts write a number in front of the text of each task and each step.

```markdown
- [ ] 1: publish the merge requests in: `review.md`
  - [ ] 2: open the merge requests
  - [ ] 3: if a pipeline fails, find the cause
- [ ] 4: wash the hippo
```

- The number has only digits and does not start with 0. A colon, a space, and the text follow it. Without the colon and the space, the digits are text.
- `--task` and `--parent` take this number. `--at` does not. It is a position among siblings.
- Each number occurs once in a workday. It does not change when tasks are added, moved, or deleted.
- A new task gets the number after the highest one in the workday, at any position. A new workday that receives no task from another day starts from 1.
- The number is not part of the text. Scripts write it, and `--text` is always text.
- A number that is not in the workday gives the error `task 49 is not in the workday`. The file does not change.

An open workday without numbers gets them from the first script that uses it, in file order. That script is `show-tasks.py` or a script that changes the workday. A closed day keeps its file: `show-tasks.py` prints the numbers and writes nothing.

A line written by hand gets its number in the same way. In a workday that has only the tasks 48 and 50:

| Line written by hand | Line after the script |
| --- | --- |
| `- [ ] wash the hippo` | `- [ ] 51: wash the hippo` |
| `- [ ] 3 hippos to wash` | `- [ ] 51: 3 hippos to wash` |
| `- [ ] 3: hippos to wash` | the same line. It is task 3, "hippos to wash" |
| `- [ ] 10:30 call Gertie` | `- [ ] 51: 10:30 call Gertie` |
| `- [ ] 48: walk the goldfish`, below the first 48 | `- [ ] 51: walk the goldfish` |

When a task goes to another workday:

| Script | Number |
| --- | --- |
| `close-day.py`, `merge-days.py` | The task keeps its number. If the destination already uses that number, the task gets the one after the highest. A task that is split between two days has the same number on both, unless the destination already uses it. |
| `start-tracker.py --from` | The copied tasks get new numbers, from 1. |
| `postpone-task.py` | The future activity has the text without the number. |

When a script looks for a task that is already present, it ignores the number.

## Task line

- `<number>` is described in [Numbers](#numbers).
- `<short text>` is the short task description. It can be in any language.
- `in:` lists zero or more input files. Omit it when there are no inputs.
- `out:` lists zero or more files that belong to the workday and to the current stream. Omit it when there are no such files.
- A line with neither marker is valid. A task can have no files.
- Paths sit in backticks.
- `in:` and `out:` are markers only when a path in backticks follows them, and only at the end of the line. After the `in:` paths, the line ends or continues with `out:` and its paths. Everywhere else they are words of the text.
- `out:` must follow `in:`. Scripts refuse a line with the two lists in the other order.
- A space after `in:` or `out:` is optional. Commas between paths are optional. Periods and semicolons are allowed too, between the paths and at the end of the line. These lists name the same files: `in:`a.md`,`quack.mp3`` and `in: `a.md`, `quack.mp3``. The older form `in: `a.md` `quack.mp3`` names the same files too.
- Scripts write a space after `in:` and after `out:`, and they write no commas between paths.
- Put nothing else on the line. No result, no worker name. The only date is the date of a reminder.

`out:` holds results, analyses, and other notes for this stream. A question, a document request, or an analysis that does not become product code can be an `out:` file. On stream `amici-animali`, `report_lavaggio_ippopotamo.md` is a valid `out:`. A verification report for the stream is a valid `out:` too.

A file that becomes part of a codebase is not an `out:`. Commit that file in the codebase. Do not put `../docs/usage.md` or `../docs/format.md` on `out:` when those files are the product of the task.

| Line, after the number | Text | `in:` | `out:` |
| --- | --- | --- | --- |
| ``check in: which order the merge requests go`` | the whole line | | |
| ``check in: `a.md` which order`` | the whole line | | |
| ``read in:`a.md`,`quack.mp3` out: `b.md`.`` | `read` | `a.md`, `quack.mp3` | `b.md` |
| ``find what goes out: and why in: `a.md` out: `b.md` `` | `find what goes out: and why` | `a.md` | `b.md` |
| ``read out: `b.md` in: `a.md` `` | error `out: must follow in:` | | |

`add-task.py` writes a line in this shape. Example:

```text
python3 scripts/add-task.py --workday JIRA-910623/2026-12-18.md --text "the cabbage climb" --in descent.md --out cabbages.md road.md
```

Result:

```markdown
- [ ] 3: the cabbage climb in: `descent.md` out: `cabbages.md` `road.md`
```

Without `--at`, `add-task.py` appends. `--at <n>` inserts at a 1-based position among siblings. Without `--parent`, siblings are the top level. With `--parent`, siblings are that parent's children. Several `--text` values with `--at` enter in order, starting at `--at`. An `--at` past the end is refused. `--at` equal to the sibling count plus one is the same as append.

`--done` after a `--text` writes that task as `- [x]`. It applies only to the `--text` before it. `start-tracker.py` accepts it too.

```text
python3 scripts/add-task.py --workday JIRA-910623/2026-12-28.md --text "wash the hippo" --done --text "walk the goldfish"
```

```markdown
- [x] 1: wash the hippo
- [ ] 2: walk the goldfish
```

`add-task.py` refuses to write to a closed day.

`move-task.py` moves a task that is already written. It is not a user skill. `--task` is the number of the task. `--at` and `--parent` use the same model as `add-task.py`. The script removes the task, then inserts it. Children move with the task, and all the numbers stay the same.

`add-in.py` and `add-out.py` add one or more files to `in:` or `out:` of a task that is already written. A file that is already in the list is not added again.

```text
python3 scripts/add-in.py --workday JIRA-910623/2026-12-28.md --task 3 --in review.md test.md
```

## Check off and reopen

`check-task.py` changes `- [ ]` to `- [x]`. With `--reopen` it changes `- [x]` back to `- [ ]`.

```text
python3 scripts/check-task.py --workday JIRA-910623/2026-12-28.md --task 2 --reopen
```

| Case | With `--reopen` |
| --- | --- |
| `- [x]` | Becomes `- [ ]`. On a task with steps, only its own box changes. |
| `- [ ]` | Stays `- [ ]`. |
| `- [-]` | Error. The file does not change. |
| Closed day | Error with the name of the open day, if there is one. The file does not change. |

## Show the boxes

`show-tasks.py` prints the headline and one line for each box, with its number. It leaves out the reminder. It reads closed days too.

```text
python3 scripts/show-tasks.py --workday JIRA-910623/2026-12-28.md
```

```text
JIRA-910623 - 2026-12-28 - 😺
- [ ] 1: publish the merge requests in: `review.md`
  - [x] 2: open the merge requests
  - [ ] 3: if a pipeline fails, find the cause
- [ ] 4: wash the hippo
```

The scripts that take `--workday` and change it are `add-task.py`, `add-in.py`, `add-out.py`, `check-task.py`, and `move-task.py`. Each one prints its message, a blank line, and the boxes after the change, in the same form:

```text
checked task 2: open the merge requests

JIRA-910623 - 2026-12-28 - 😺
- [ ] 1: publish the merge requests in: `review.md`
  - [x] 2: open the merge requests
```

## Reminders

A reminder is a top-level task with a full date in parentheses at the end of its text. Reminders are the last tasks of the list. The agent does not do a reminder before its date.

```markdown
- [ ] 1: wash the hippo
- [ ] 2: call Gertie (2027-01-04)
```

## Trees

Each level indents with two spaces.

```markdown
- [ ] 1: write the chapter out: `chapter.md`
  - [ ] 2: collect sources out: `sources.md`
    - [ ] 3: search the papers out: `papers.md`
  - [ ] 4: draft the text in: `sources.md` out: `chapter.md`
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
- `references/workday-format.md` in the `ct-mode` skill, if the skill asks for it

It does not read `future-activities.md` or `future-activities/` during current work. It does not read another task's `out:` files unless this task lists them as `in:`.

## What an agent writes

The agent writes stream results only to the `out:` files. If a stream result has no `out:`, the agent proposes a file name and adds it with `scripts/add-out.py`. If the task changes the codebase, the agent edits those files and leaves them off `out:`. The agent checks a finished checkbox with `scripts/check-task.py`. The agent moves a written task with `scripts/move-task.py`. It takes `--task` from the line that the user pasted, from `show-tasks.py`, or from the boxes that the last script printed.

The agent does not edit the workday by hand. The user may check, add, or reorder by hand. If the task is already `- [x]` before the agent starts, the agent does not do it again, and says so. To run it again, the user first asks the agent to reopen it. If the user checks it off while the agent works, the agent finishes it and says so in the report. If the user reordered the list, the numbers do not change, and the agent does the best possible work.

A skipped or blocked step stays `- [ ]`, and the task that contains it stays `- [ ]` too. A step is skipped when it depends on a condition that did not occur. It is blocked when it cannot be done now, for example because an `in:` file is missing.

If an `in:` file is missing, leave the checkbox open. Write the problem in the observations `out:` file when the line names one. Do not write the error on the workday.

## What does not go in the workday

Results, comments, times, and log links stay out. If the task produces observations, those go in the `out:` file named on the line.

The reminder does not carry results, times, or the state of other tasks. It names only the `ct:ct-mode` skill. It does not explain the format.
