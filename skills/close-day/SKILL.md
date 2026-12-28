---
name: close-day
description: Closes one Cat-Tracker workday and moves unfinished checkboxes to another day. Use when the user asks to close the day, finish today's tracker, or run close-day.
---

# close-day

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Close one day of a stream. Only unfinished checkboxes move.

## Steps

1. Run `python3 <scripts>/close-day.py --context <stream>`.
2. To close a date other than today, add `--day YYYY-MM-DD`.
3. To pick the destination, add `--to YYYY-MM-DD`.

Without `--to`, the destination is the next working day after the closed date. When you close a day late and that destination is in the past, the script moves the work to today. If today is already closed or is not a working day, it uses the next working day. You can close a day that is not a working day, but work cannot move onto one.
