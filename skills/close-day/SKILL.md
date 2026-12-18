---
name: close-day
description: Closes one Cat-Tracker workday and moves unfinished checkboxes to another day. Use when the user asks to close the day, finish today's tracker, or run close-day.
---

# close-day

Close one stream day. Move only unfinished checkboxes.

## Steps

1. Resolve `--context`. If the user gave a slug and the stream directory is unclear, ask for the path.
2. Read [references/workday-format.md](references/workday-format.md) if you need the file shape.
3. Run `python3 ../../scripts/close-day --context <stream>` from this skill directory. Add `--day YYYY-MM-DD` to close a date other than today. Add `--to YYYY-MM-DD` to pick the destination.
4. Show the script output. Do not edit the workday by hand.

Without `--to`, the destination is the next working day after the closed date. Closing a non-working day is allowed. Moving work onto a non-working day is not.

## Further reading

- Tree rules and destination files: [references/workday-format.md](references/workday-format.md)
