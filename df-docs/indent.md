# Indent

The change is in `parse_workday` and `TASK_RE`, in `scripts/cat_tracker/workday.py`. All the scripts read workdays through this function.

## Levels

**Requirement.** The scripts accept a checkbox line with any indent, and find a level for it.

**Why.** Many editors indent a Markdown list by four spaces or by a tab, and a person who edits by hand can be careless. The scripts follow Postel's law: they are liberal in what they read and strict in what they write.

**Requirement.** The scripts write two spaces for each level. The next change through a script makes the indent of the whole file uniform.

**Requirement.** The level of a line comes from the comparison of its indent with the line before it, and then with the levels that are open:

| Indent of the line | Result |
| --- | --- |
| More than the line before it | A step of that line, whatever the width |
| Equal to an open level | A sibling of the last task at that level |
| Less than the line before it, and between two open levels | It closes the deeper level, and is a sibling of the last task at the outer one |
| Less than the line before it, and between the top level and the first level of steps | A sibling of the last step at that first level |

**Why.** A file with a consistent indent gets the levels that Python gives to its blocks. The last row keeps an indented line under its task, because only a line at the left edge looks like a top-level task.

## Consistent indent

The steps of the two tasks have different widths, and `buy soap` closes the level of `find the tap`:

```markdown
- [ ] wash the hippo
    - [ ] fill the tub
      - [ ] find the tap
    - [ ] buy soap
- [ ] call Gertie
   - [ ] find the number
```

A script writes them like this:

```markdown
- [ ] 1: wash the hippo
  - [ ] 2: fill the tub
    - [ ] 3: find the tap
  - [ ] 4: buy soap
- [ ] 5: call Gertie
  - [ ] 6: find the number
```

## Indent that matches no open level

**Requirement.** In this workday, `ubriaco` closes the level of task 3. It is a sibling of task 2, under `ciao`:

```markdown
- [ ] ciao
 - [ ] 2: sono
      - [ ] 3: un castorino
   - [ ] ubriaco
```

**Requirement.** The lines without a number get one, as in every other workday. A script writes:

```markdown
- [ ] 4: ciao
  - [ ] 2: sono
    - [ ] 3: un castorino
  - [ ] 5: ubriaco
```

Here `buy soap` is between the top level and the first level of steps. It is a step of `wash the hippo`, after `fill the tub`:

```markdown
- [ ] wash the hippo
    - [ ] fill the tub
  - [ ] buy soap
```

## Message to the user

**Requirement.** When a line is indented less than the line before it and matches no open level, the script corrects the file and prints one line for that task, before the numbered boxes:

```text
the indent of task 5 matched no level: "ubriaco" is now a step of task 4, "ciao"
```

The agent already shows the user the message of a script, so the skills stay as they are. If the level is wrong, `move-task.py` corrects it.

**Requirement.** For a line that lands at the top level, the message ends with `is now a top-level task`.

**Requirement.** `close-day.py`, `merge-days.py`, and `postpone-task.py` print no boxes. They print these lines after their own message, for each workday that they read and write.

**Why.** These scripts also rewrite the indent, so the user has to see the choice there too.

## How the parser finds the level

**Requirement.** An indent contains spaces and tabs. Its width is the column where the text starts, and a tab goes to the next multiple of 4.

**Why.** Markdown uses tab stops of 4 columns.

**Requirement.** `parse_workday` keeps the width of the line before, and a stack of the open levels. Each level has its last task and the smallest width that a line had at that level. For each checkbox line:

1. The first line of the file is a top-level task, whatever its indent.
2. If the line is wider than the line before it, it is a step of that line. Add its level to the stack.
3. Otherwise, remove levels from the top of the stack while their smallest width is more than the width of the line. Stop at the first level of steps if the line is wider than the smallest width of the top level. The line is a sibling at the level that remains. Its task replaces the one of the level, and its width becomes the smallest one if it is less.

**Requirement.** Each level also keeps the width of its last task. A line matches a level when its width is the smallest one of that level or the one of its last task.

**Why.** After `ubriaco`, another step with the same three spaces is aligned with it. It gets no message.

Blank lines do not count.

The errors `indent is not a multiple of 2` and `has a broken tree indent` go away.
