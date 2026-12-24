---
name: find-open-days
description: Lists Cat-Tracker streams that still have an open workday and suggests a merge when one stream has several. Use when the user asks which days are open, to find open trackers, or to run find-open-days.
---

# find-open-days

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Find the streams with at least one open day. The script only lists.

## Steps

1. Run `python3 <scripts>/find-open-days.py`. Pass `--path <dir>` when the user named a directory. Without it, the script searches the working directory.
2. An empty list means that no day is open. Say so.
3. A line with more than one date is a stream with several open days. Suggest to merge them. After the user says yes, run `python3 <scripts>/merge-days.py --context <stream>`.
