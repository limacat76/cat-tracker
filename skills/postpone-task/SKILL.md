---
name: postpone-task
description: Moves work out of the current Cat-Tracker stream into future-activities. Use when the user asks to postpone a task, defer work, or record a future activity.
---

# postpone-task

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Write a future activity. Do not resume it later unless the user asks.

## Steps

1. For a checkbox on a workday, run `python3 <scripts>/postpone-task.py --context <stream> --from YYYY-MM-DD --task <n>`. `--from` is the date of that workday.
2. For work that is not on a workday, run `python3 <scripts>/postpone-task.py --context <stream> --text "<short text>"`.
3. When the reason is known, add `--why "<reason>"`.
