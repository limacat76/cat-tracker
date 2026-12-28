---
name: start-tracker
description: Creates a Cat-Tracker stream with one workday and optional tasks copied from another stream. Use when the user asks to start a tracker, open a new stream, or run start-tracker.
---

# start-tracker

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Create one stream directory with one workday.

## Steps

1. Take the slug of the new stream from the user.
2. Run `python3 <scripts>/start-tracker.py --context <slug> --text "<short text>"`. Repeat `--text` for more tasks. When the user names a date, add `--day YYYY-MM-DD`. Without `--day`, the script uses today, or the next working day if today is already closed.
3. To copy another stream, add `--from <source-stream>`. The script copies the tasks of every workday in that stream, open and closed, as `- [ ]`. It copies no files and no future activities. Tell the user to correct the copied text when the new stream is not the same work.
4. If the output contains `already has an open day`, the stream has an open day and the script wrote nothing. Add the tasks to that day with [add-task](../add-task/SKILL.md).
5. If the output contains `ignored by git:`, tell the user that git ignores the stream, and that deleting that `.gitignore` is enough to version it.
