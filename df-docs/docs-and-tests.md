# Documentation and tests

## docs/format.md

**Requirement.** `docs/format.md` explains the rule for the [indent](indent.md).

**Proposal.** In the section "Trees", this text replaces the line "Each level indents with two spaces.":

```markdown
Scripts write two spaces for each level. In a line written by hand, the indent can have any width, in spaces or tabs:

- A line that is indented more than the line before it is a step of that line.
- A line that is indented less must have the same indent as an open level above it. Otherwise the scripts refuse the file.
- Use only spaces or only tabs under the same task. The scripts refuse the file when the level of a line depends on the width of a tab.

The next script that changes the workday writes the whole file with two spaces for each level.
```

Usiamo la postel law, se l'utente è un castoro ubriaco che guida un camioncino dei gelati mentre i ghiaccioli finiscono per strada, si prende il suo indent e glielo si rimette. O al limite gli si mostra e si chiede se era quella la sua intenzione.

```
- [ ] ciao
 - [ ] 2: sono
      - [ ] 3: un castorino
   - [ ] ubriaco
```

In questo caso ubriaco chiude 3 e finisce alla pari di 2, sotto ciao.
Nota, controlliamo anche che ciao e ubriaco prendano dei numeri.

## Unit tests

**Proposal.** The tests are in `tests/test_plugin.py` and use `show-tasks.py` on an open day.

These indents give the tree on the right, and the file then has two spaces for each level:

| Indents, line by line | Levels |
| --- | --- |
| 0, 4 spaces, 4 spaces | 0, 1, 1 |
| 0, 3 spaces, 0, 2 spaces | 0, 1, 0, 1 |
| 0, 2 spaces, 6 spaces, 2 spaces | 0, 1, 2, 1 |
| 0, 1 tab, 2 tabs, 1 tab | 0, 1, 2, 1 |
| 0, 1 tab, 0, 4 spaces | 0, 1, 0, 1 |

These indents give an error on the last line, and the file stays as it is:

| Indents, line by line | Message |
| --- | --- |
| 0, 4 spaces, 2 spaces | `unindent does not match any outer level` |
| 0, 4 spaces, 1 tab | `inconsistent use of tabs and spaces in indent` |
| 0, 8 spaces, 1 tab | `inconsistent use of tabs and spaces in indent` |
| 2 spaces | `unexpected indent` |

**Requirement.** One more test runs `check-task.py` on a day with steps indented by four spaces. The box changes, and the whole file has two spaces for each level.
