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

The agent does not edit the workday by hand. The user may check, add, or reorder by hand.

What an agent reads and writes when it runs a task is in [run-task](../skills/run-task/SKILL.md) and in [workday-format.md](../skills/ct-mode/references/workday-format.md).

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

## Reminders

A reminder is a top-level task with a full date in parentheses at the end of its text. Reminders are the last tasks of the list. The agent does not do a reminder before its date.

```markdown
- [ ] 1: wash the hippo
- [ ] 2: call Gertie (2027-01-04)
```

## Trees

Scripts write two spaces for each level. In a line written by hand, the indent can have any width, in spaces or tabs:

- A line that is indented more than the line before it is a step of that line.
- A line that is indented less goes back to the level above it that has the same indent. If no level has that indent, it goes to the nearest level that is indented less, but it stays a step if it is indented more than the top-level tasks.
- A tab goes to the next multiple of 4 columns.

The next script that changes the workday writes the whole file with two spaces for each level.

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
