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

A reminder is a top-level task with a full date in parentheses at the end of its text. Reminders are the last tasks of the list. Do not do a reminder before its date.

```markdown
- [ ] call Gertie (2027-01-04)
```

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

Do not read another task's `out:` files unless this task lists them as `in:`.

## What to write

Write stream results only to the `out:` files. If a stream result has no `out:`, propose a file name and add it with `add-out.py`. If the task changes the codebase, edit those files and leave them off `out:`.

If the current task is already checked, note that in the final report and do not ask. If the user reordered the list by hand, do the best possible work with the new order.

If an `in:` file is missing, leave the checkbox open. Write the problem in the observations `out:` file when the line names one. Do not write the error on the workday.
