---
name: add-task
description: Adds one or more tasks to a Cat-Tracker workday through the tracker script. Use when the user asks to add a task, append work to today, or run add-task.
---

# add-task

Add tasks to an existing workday. The agent does not edit the file by hand. The user may.

Stay in the working directory. Call the script by its path under this skill directory. Do not `cd` into the skill directory.

## Steps

1. Find the workday path.
2. Re-read the numbered checkbox list.
3. Run `python3 <this skill directory>/../../scripts/add-task --workday <file> --text "<short text>"`. Repeat `--text` for more than one task.
4. After each `--text`, pass `--in` and `--out` paths for that task when the user named files.
5. Pass `--parent <n>` to add child steps under an existing checkbox. `--task` numbers are 1-based in file order.
6. Pass `--at <n>` to insert at a 1-based position among siblings. Without `--parent`, siblings are the top level. With `--parent`, siblings are that parent's children. Without `--at`, new tasks go at the end.
7. To move a task already on the workday, re-read the numbered list, then run `python3 <this skill directory>/../../scripts/move-task --workday <file> --task <n>`. Pass `--at <n>` and `--parent <n>` with the same sibling rules as `add-task`. The script removes the task, then inserts it. Children move with it. Do not leave that move to the user.
8. After adding or moving, re-read the numbered checkbox list. Later `--task` and `--parent` numbers follow that new list.

Example:

```text
python3 <this skill directory>/../../scripts/add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

## Further reading

- Line shape: [references/workday-format.md](references/workday-format.md)
