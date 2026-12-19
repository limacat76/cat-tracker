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
- [ ] <short text> in: `<path>` `<path>` out: `<path>` `<path>`
```

- `- [ ]` is open.
- `- [x]` is done.
- `- [-]` is a tree parent left on a closed day. Do not execute it.

`in:` and `out:` are optional. Paths sit in backticks. A line with neither marker is valid. Put nothing else on the line.

Trees indent with two spaces per level. A child is a checkbox and may have its own `in:`, `out:`, and children.

Paths are relative to the stream directory unless they are absolute.

## Reminder

The file ends with this reminder. Scripts write it. Do not edit it.

```markdown
## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`. If present, read the skill file `references/workday-format.md`.
```

## What to read

Read the current workday, the headline, the reminder, the given task line, child steps if the task is a tree, and the files named in `in:` on that task or on the steps you execute.

Do not read `future-activities.md` or `future-activities/` during current work. Do not read another task's `out:` files unless this task lists them as `in:`.

## What to write

Write results only to the `out:` files. If a task has no `out:`, propose a file name and add it with the plugin script `scripts/add-out`. Check a finished checkbox with `scripts/check-task`. Move a written task with `scripts/move-task`. `--task` is the 1-based checkbox number in file order. `--at` is the 1-based destination among siblings. `--parent` is the destination parent. Without `--parent`, the destination is the top level. Without `--at`, the task goes at the end of those siblings. The script removes the task, then inserts it with the same `--at` rules as `add-task`. Children move with the task. Re-read the numbered list before `check-task`, `add-out`, `add-task`, or `move-task`. `check-task` prints the number and the task text. Stay in the working directory and call scripts by path. The agent does not edit the workday by hand. The user may check, add, or reorder by hand. If the current task is already checked, note that in the final report and do not ask. If the user reordered the list by hand, re-read the numbers and do the best possible work.

If an `in:` file is missing, leave the checkbox open. Write the problem in the observations `out:` file when the line names one. Do not write the error on the workday.
