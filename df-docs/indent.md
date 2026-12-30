# Indent

The change is in `parse_workday` and `TASK_RE`, in `scripts/cat_tracker/workday.py`. All the scripts read workdays through this function.

## Levels

**Requirement.** The level of a line comes from the comparison of its indent with the levels that are open, as in Python.

**Why.** Many editors indent a Markdown list by four spaces or by a tab. A workday edited by hand has to keep working with them.

| Indent of the line | Result |
| --- | --- |
| More than the line before it | A step of that line, whatever the width |
| Equal to an open level | A sibling of the last task at that level |
| Less than the line before it, and equal to no open level | Error |

**Requirement.** An indent can contain spaces and tabs. An indent whose level depends on the width of a tab is an error.

**Requirement.** The scripts write two spaces for each level. The next change through a script makes the indent of the whole file uniform.

These lines are valid. The steps of the two tasks have different widths, and `buy soap` closes the level of `find the tap`:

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

## Comparison of two indents

**Proposal.** Measure each indent twice: once with a tab that goes to the next multiple of 8 columns, and once with a tab that counts as one column. Two indents are comparable when both measures give the same answer: more, equal, or less. If the measures disagree, the line is an error.

**Why.** Python uses these two measures, so the scripts accept and refuse the same indents as Python.

**Proposal.** `parse_workday` keeps a stack of the open levels, with the two measures and the task of each one. The stack starts with column 0, which is the level of the top-level tasks and has no task. For each checkbox line:

1. If the first measure is more than the one at the top of the stack, the second must be more too. The line is a step of the task at the top. Add its level to the stack. If the top has no task, the line is the first one of the file, and it is an error.
2. Otherwise, remove levels from the top while their first measure is more than the one of the line. The first measure of the level that remains must be equal to the one of the line, and then the second must be equal too. The line is a sibling at that level, and its task replaces the one of the level.

Blank lines do not count.

## Errors

**Requirement.** A line that is indented less and matches no open level gives the message `unindent does not match any outer level`.

```markdown
- [ ] wash the hippo
    - [ ] fill the tub
  - [ ] buy soap
```

```text
hippo/2026-12-29.md:5 unindent does not match any outer level
```

**Proposal.** The other two errors also use the words of Python. All three have the path and the line number in front, and they replace `indent is not a multiple of 2` and `has a broken tree indent`.

| Case | Message |
| --- | --- |
| The two measures disagree | `inconsistent use of tabs and spaces in indent` |
| The first task of the file is indented | `unexpected indent` |
