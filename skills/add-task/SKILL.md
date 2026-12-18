---
name: add-task
description: Adds one or more tasks to a Cat-Tracker workday through the tracker script. Use when the user asks to add a task, append work to today, or run add-task.
---

# add-task

Add tasks to an existing workday. Do not edit the file by hand.

## Steps

1. Find the workday path.
2. Run `python3 ../../scripts/add-task --workday <file> --text "<short text>"` from this skill directory. Repeat `--text` for more than one task.
3. After each `--text`, pass `--in` and `--out` paths for that task when the user named files.
4. Pass `--parent <n>` to add child steps under an existing checkbox. `--task` numbers are 1-based in file order.

Example:

```text
python3 ../../scripts/add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

## Further reading

- Line shape: [references/workday-format.md](references/workday-format.md)
