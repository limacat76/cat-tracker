# Workday format

A workday file is named `YYYY-MM-DD.md` and lives in the stream directory `<slug>/`.

## Headline

The first line is `<slug> - <YYYY-MM-DD> - <icon>`.

- `😺` means the day is open.
- `⭐️` means the day is closed.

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

Each task and each step has a number, followed by a colon and a space. Scripts write it. The numbers can have gaps and can be out of order. Digits without the colon and the space are text: `3 hippos to wash`.

```markdown
- [ ] 1: publish the merge requests in: `review.md`
  - [ ] 2: open the merge requests
  - [ ] 3: if a pipeline fails, find the cause
- [ ] 4: wash the hippo
```

## Input and output lists

`in:` and `out:` are markers only when a path in backticks follows them, and only at the end of the line. After the `in:` paths, the line ends or continues with `out:` and its paths. Everywhere else they are words of the text: ``check in: `a.md` which order`` names no file.

## Trees and paths

A step is a checkbox indented under its task. It may have its own `in:`, `out:`, and steps.

Paths are relative to the stream directory unless they are absolute.

## Inputs and outputs

`in:` names files this task reads.

`out:` names files that belong to the workday and to the current stream. Use `out:` for results, analyses, and other notes that stay with this stream.

A file that becomes part of a codebase is not an `out:`. Commit that file in the codebase. Do not list it on the task line.

On stream `amici-animali`, `report_lavaggio_ippopotamo.md` or a verification report is a valid `out:`. The washed hippo that stays in the product is committed in the codebase.

## Agent instructions

The file ends with a section `## Agent instructions`, which the scripts write. Change the workday, this section included, only through the scripts.

## What to write

Write stream results only to the `out:` files. If a stream result has no `out:`, propose a file name and add it with `add-out.py`. If the task changes the codebase, edit those files and leave them off `out:`.

If the user reordered the list by hand, do the best possible work with the new order.

If an `in:` file is missing, write the problem in the observations `out:` file when the line names one. Do not write it on the workday.
