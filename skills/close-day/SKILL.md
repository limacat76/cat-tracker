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

Without `--to`, the script chooses the destination and prints it, also when you close a day late.
