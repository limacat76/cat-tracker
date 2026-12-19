---
name: start-tracker
description: Creates a Cat-Tracker stream with one workday and optional tasks copied from another stream. Use when the user asks to start a tracker, open a new stream, or run start-tracker.
---

# start-tracker

Create one stream directory and one workday. Copy checkbox text when asked. Do not copy input or output files.

Stay in the working directory. Call the script by its path under this skill directory. Do not `cd` into the skill directory.

## Steps

1. Take the new stream slug from the user. Use today unless the user named a date.
2. If the user named tasks, run `python3 <this skill directory>/../../scripts/start-tracker --context <slug> --text "<short text>"`. Repeat `--text` for more tasks. Add `--day YYYY-MM-DD` when the date is not today.
3. If the user asked to copy another stream, add `--from <source-stream>`. The script copies intent checkboxes from every workday in that stream, open and closed, as `- [ ]`. It does not copy files or `future-activities`.
4. Tell the user to correct copied task text when the new stream is not the same work.
5. To move a written task on the new workday, call `scripts/move-task`. Do not leave that move to the user.

## Further reading

- Workday shape: [references/workday-format.md](references/workday-format.md)
