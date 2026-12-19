---
name: find-open-days
description: Lists Cat-Tracker streams that still have an open workday and suggests a merge when one stream has several. Use when the user asks which days are open, to find open trackers, or to run find-open-days.
---

# find-open-days

Find streams with at least one open day.

Stay in the working directory. Call the script by its path under this skill directory. Do not `cd` into the skill directory.

## Steps

1. Run `python3 <this skill directory>/../../scripts/find-open-days`. Pass `--path <dir>` when the user named a root. With no path, the script uses the current directory.
2. Show the list. An empty list means no open day.
3. If a line has more than one date, that stream has several open days. Suggest `merge-days` for that stream. Do not merge until the user says yes.
4. After yes, run `python3 <this skill directory>/../../scripts/merge-days --context <stream>`.

The search script only lists. It does not close days. To move a written task, call `scripts/move-task`. Do not leave that move to the user.

## Further reading

- Workday headline icons: [references/workday-format.md](references/workday-format.md)
