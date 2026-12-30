---
name: close-day
description: Closes today's Cat-Tracker workday, or the earlier days left open, and moves unfinished checkboxes to another day. Use when the user asks to close the day, finish today's tracker, or run close-day.
---

# close-day

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Close today, or the days that were left open before it. Only unfinished checkboxes move.

## Steps

1. Run `python3 <scripts>/close-day.py --context <stream>`. The script chooses what to close: today if it is open, otherwise all the open days before today. Do not ask for confirmation.
2. Add `--day YYYY-MM-DD` only when the user names a day other than today.
3. Add `--to YYYY-MM-DD` only when the user names the destination.
4. The script prints one line for each day that it closes. If those days are not today, name them in the reply, such as "I closed 28 December, not today".

Without `--to`, the script chooses the destination and prints it, also when you close a day late.

## When nothing closes

Do not add `--day` on your own. Tell the user what the message means:

- `<stream> has no open day until <date>; pass --day to close it`: today has no open day. Name the next one, such as "the next open day is 31 December".
- `<stream> has no open day`: no day of the stream is open.
