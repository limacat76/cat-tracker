---
name: postpone-task
description: Moves work out of the current Cat-Tracker stream into future-activities. Use when the user asks to postpone a task, defer work, or record a future activity.
---

# postpone-task

Write a future activity. Do not resume it later unless the user asks.

Stay in the working directory. Call the script by its path under this skill directory. Do not `cd` into the skill directory.

## Steps

1. Resolve `--context`.
2. If the user named an existing checkbox, re-read the numbered checkbox list, then run `python3 <this skill directory>/../../scripts/postpone-task --context <stream> --from YYYY-MM-DD --task <n>`.
3. If there is no checkbox, run `python3 <this skill directory>/../../scripts/postpone-task --context <stream> --text "<short text>"`.
4. Add `--why "<reason>"` when the reason is known.
5. Do not open `future-activities.md` or `future-activities/` after the script returns, except to confirm the path it printed.
6. To move a written task on the workday, call `scripts/move-task`. Do not leave that move to the user.

`--task` is the 1-based checkbox number in file order, including nested steps.

## Further reading

- Workday lines: [references/workday-format.md](references/workday-format.md)
