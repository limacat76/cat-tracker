---
name: add-task
description: Adds one or more tasks to a Cat-Tracker workday through the tracker script. Use when the user asks to add a task, append work to today, or run add-task.
---

# add-task

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Add tasks to an existing workday.

## Steps

1. Find the workday file.
2. Run `python3 <scripts>/add-task.py --workday <file> --text "<short text>"`. Repeat `--text` for more than one task.
3. After each `--text`, pass `--in` and `--out` with the files that the user named for that task.
4. To add steps under a task, pass `--parent <n>`.
5. To insert at a position, pass `--at <n>`. Several `--text` values enter in order from that position.

Example:

```text
python3 <scripts>/add-task.py --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```
