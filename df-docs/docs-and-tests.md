# Documentation, tests, and version

## docs/format.md

**Requirement.** `docs/format.md` explains the rule for the [indent](indent.md).

**Requirement.** In the section "Trees", this text replaces the line "Each level indents with two spaces.":

```markdown
Scripts write two spaces for each level. In a line written by hand, the indent can have any width, in spaces or tabs:

- A line that is indented more than the line before it is a step of that line.
- A line that is indented less goes back to the level above it that has the same indent. If no level has that indent, it goes to the nearest level that is indented less, but it stays a step if it is indented more than the top-level tasks.
- A tab goes to the next multiple of 4 columns.

The next script that changes the workday writes the whole file with two spaces for each level.
```

## Unit tests

**Requirement.** The tests are in `tests/test_plugin.py` and use `show-tasks.py` on an open day.

These indents give the levels on the right, and the file then has two spaces for each level:

| Indents, line by line | Levels |
| --- | --- |
| 0, 4 spaces, 4 spaces | 0, 1, 1 |
| 0, 3 spaces, 0, 2 spaces | 0, 1, 0, 1 |
| 0, 2 spaces, 6 spaces, 2 spaces | 0, 1, 2, 1 |
| 0, 1 tab, 2 tabs, 1 tab | 0, 1, 2, 1 |
| 0, 1 tab, 0, 4 spaces | 0, 1, 0, 1 |
| 0, 4 spaces, 1 tab | 0, 1, 1 |
| 0, 8 spaces, 1 tab | 0, 1, 1 |
| 0, 4 spaces, 2 spaces | 0, 1, 1 |
| 0, 4 spaces, 8 spaces, 2 spaces | 0, 1, 2, 1 |
| 0, 2, 4, 8, 6, 4 spaces | 0, 1, 2, 3, 2, 2 |
| 2 spaces, 4 spaces, 2 spaces | 0, 1, 0 |
| 2 spaces, 0, 2 spaces | 0, 0, 1 |

**Requirement.** One test uses the workday with `ciao` and `ubriaco` in [indent.md](indent.md#indent-that-matches-no-open-level). It checks the tree, and that `ciao` gets the number 4 and `ubriaco` the number 5.

**Requirement.** The same test checks the [message](indent.md#message-to-the-user) for `ubriaco`.

**Why.** Scripts that never print the message pass all the other tests on this page. Only this check fails on them.

**Requirement.** A workday with a consistent indent prints no message.

**Requirement.** One more test runs `check-task.py` on a day with steps indented by four spaces. The box changes, and the whole file has two spaces for each level.

## Version

**Requirement.** The version is 0.4.2, in `.claude-plugin/plugin.json` and in `.grok-plugin/plugin.json`.

**Why.** The interface towards the user stays the same.
