# Workday format

A workday file is named `YYYY-MM-DD.md` and lives in the stream directory `<slug>/`.

## Headline

The first line is `<slug> - <YYYY-MM-DD> - <icon>`.

- `😺` means the day is open.
- `⭐️` means the day is closed.

Do not put an HTML comment under the headline.

## Checkboxes

After the headline come the tasks. Each task is one checkbox line.

```markdown
- [ ] <number>: <short text> in: `<path>` `<path>` out: `<path>` `<path>`
```

- `- [ ]` is open.
- `- [x]` is done.
- `- [-]` is a tree parent left on a closed day. Do not execute it.

`in:` and `out:` are optional. Paths sit in backticks. A line with neither marker is valid. Put nothing else on the line.

## Numbers

Each task and each step has a number, followed by a colon and a space. Scripts write it.

```markdown
- [ ] 1: publish the merge requests in: `review.md`
  - [ ] 2: open the merge requests
  - [ ] 3: if a pipeline fails, find the cause
- [ ] 4: wash the hippo
```

- `--task` and `--parent` take this number.
- Each number occurs once in a workday. It does not change when tasks are added, moved, or deleted, so the numbers can have gaps and can be out of order.
- A new task gets the number after the highest one in the workday.
- The number is not part of the text. Leave it out of `--text`.
- Digits without the colon and the space are text: `3 hippos to wash`.
- A line written by hand gets its number from the first script that uses the workday. If a line repeats a number that is already used above it, it gets a new one.
- A task that moves to another day keeps its number, unless that day already uses it.

## Reminders

A reminder is a top-level task with a full date in parentheses at the end of its text. Reminders are the last tasks of the list. Do not do a reminder before its date.

```markdown
- [ ] 5: call Gertie (2027-01-04)
```

## Input and output lists

`in:` and `out:` are markers only when a path in backticks follows them, and only at the end of the line. After the `in:` paths, the line ends or continues with `out:` and its paths. Everywhere else they are words of the text:

| Line | Text | `in:` | `out:` |
| --- | --- | --- | --- |
| ``check in: which order the merge requests go`` | the whole line | | |
| ``check in: `a.md` which order`` | the whole line | | |
| ``find what goes out: and why in: `a.md` out: `b.md` `` | `find what goes out: and why` | `a.md` | `b.md` |

`in:` comes before `out:`. The scripts refuse a line with `out:` first.

These `in:` lists name the same files:

```markdown
- [ ] 6: listen in:`a.md`,`quack.mp3`,`quake_for_real_dude.exe`
- [ ] 6: listen in: `a.md`, `quack.mp3`, `quake_for_real_dude.exe`
- [ ] 6: listen in: `a.md` `quack.mp3` `quake_for_real_dude.exe`
```

The same spacing and comma rules apply to `out:`. Scripts write a space after `in:` and after `out:`, and they write no commas between paths.

## Trees and paths

Trees indent with two spaces per level. A child is a checkbox and may have its own `in:`, `out:`, and children.

Paths are relative to the stream directory unless they are absolute.

## Inputs and outputs

`in:` names files this task reads.

`out:` names files that belong to the workday and to the current stream. Use `out:` for results, analyses, and other notes that stay with this stream.

A file that becomes part of a codebase is not an `out:`. Commit that file in the codebase. Do not list it on the task line.

On stream `amici-animali`, `report_lavaggio_ippopotamo.md` or a verification report is a valid `out:`. The washed hippo that stays in the product is committed in the codebase.

Do not list plugin docs such as `../docs/usage.md` as `out:` on a task that writes those docs.

## Agent instructions

The file ends with these instructions. Scripts write them when they create the file. Do not edit them. An older workday keeps the instructions it has.

```markdown
## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Before you start the task, use the skill `ct:ct-mode`, if it is available.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`.
```

## What to read

Read the current workday, the headline, the agent instructions, the given task line, child steps if the task is a tree, and the files named in `in:` on that task or on the steps you execute.

Do not read another task's `out:` files unless this task lists them as `in:`.

## What to write

Write stream results only to the `out:` files. If a stream result has no `out:`, propose a file name and add it with `add-out.py`. If the task changes the codebase, edit those files and leave them off `out:`.

If the task is already `- [x]` before you start, do not do it again, and say so. To run it again, the user first asks you to reopen it. If the user checks it off while you work, finish it and say so in the report.

A skipped or blocked step stays `- [ ]`, and the task that contains it stays `- [ ]` too. A step is skipped when it depends on a condition that did not occur. It is blocked when it cannot be done now, for example because an `in:` file is missing.

If the user reordered the list by hand, do the best possible work with the new order. The numbers do not change.

If an `in:` file is missing, leave the checkbox open. Write the problem in the observations `out:` file when the line names one. Do not write the error on the workday.
