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

These `in:` lists name the same files:

```markdown
- [ ] listen in:`a.md`,`quack.mp3`,`quake_for_real_dude.exe`
- [ ] listen in: `a.md`, `quack.mp3`, `quake_for_real_dude.exe`
- [ ] listen in: `a.md` `quack.mp3` `quake_for_real_dude.exe`
```

The same spacing and comma rules apply to `out:`. Scripts write a space after `in:` and after `out:`, and they write no commas between paths.

Trees indent with two spaces per level. A child is a checkbox and may have its own `in:`, `out:`, and children.

Paths are relative to the stream directory unless they are absolute.

## Inputs and outputs

`in:` names files this task reads.

`out:` names files that belong to the workday and to the current stream. Use `out:` for results, analyses, and other notes that stay with this stream.

A file that becomes part of a codebase is not an `out:`. Commit that file in the codebase. Do not list it on the task line.

On stream `amici-animali`, `report_lavaggio_ippopotamo.md` or a verification report is a valid `out:`. The washed hippo that stays in the product is committed in the codebase.

Do not list plugin docs such as `../docs/usage.md` as `out:` on a task that writes those docs.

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

Write stream results only to the `out:` files. If a stream result has no `out:`, propose a file name and add it with the plugin script `scripts/add-out`. If the task changes the codebase, edit those files and leave them off `out:`. Check a finished checkbox with `scripts/check-task`. Move a written task with `scripts/move-task`. `--task` is the 1-based checkbox number in file order. `--at` is the 1-based destination among siblings. `--parent` is the destination parent. Without `--parent`, the destination is the top level. Without `--at`, the task goes at the end of those siblings. The script removes the task, then inserts it with the same `--at` rules as `add-task`. Children move with the task. Re-read the numbered list before `check-task`, `add-out`, `add-task`, or `move-task`. `check-task` prints the number and the task text. Stay in the working directory and call scripts by path. The agent does not edit the workday by hand. The user may check, add, or reorder by hand. If the current task is already checked, note that in the final report and do not ask. If the user reordered the list by hand, re-read the numbers and do the best possible work.

If an `in:` file is missing, leave the checkbox open. Write the problem in the observations `out:` file when the line names one. Do not write the error on the workday.
