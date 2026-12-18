---
name: add-task
description: Adds one or more tasks to a Cat-Tracker workday through the tracker script. Use when the user asks to add a task, append work to today, or run add-task.
---

# add-task

Add tasks to an existing workday. Do not edit the file by hand.

Stay in the working directory. Call the script by its path under this skill directory. Do not `cd` into the skill directory.

## Steps

1. Find the workday path.
2. Run `python3 <this skill directory>/../../scripts/add-task --workday <file> --text "<short text>"`. Repeat `--text` for more than one task.
3. After each `--text`, pass `--in` and `--out` paths for that task when the user named files.
4. Re-read the numbered checkbox list, then pass `--parent <n>` to add child steps under an existing checkbox. `--task` numbers are 1-based in file order.
5. After adding, re-read the numbered checkbox list. Later `--task` and `--parent` numbers follow that new list.

Example:

```text
python3 <this skill directory>/../../scripts/add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

## Further reading

- Line shape: [references/workday-format.md](references/workday-format.md)
