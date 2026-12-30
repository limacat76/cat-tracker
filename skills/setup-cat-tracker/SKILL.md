---
name: setup-cat-tracker
description: Writes the user working-day setup for Cat-Tracker. Use when the user asks to set working days, include Saturday or Sunday, or run setup-cat-tracker.
---

# setup-cat-tracker

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Write the working-day file. The default is Monday to Friday. Holidays are ignored.

## Steps

1. Run `python3 <scripts>/setup-cat-tracker.py --show` and read the current days and the `source:` line. If the user only asks which days are active, answer with the days and their source, write nothing, and stop.
2. Look for two answers in all the messages of the user, the first one included:
   - **The days.** The user names at least one day to add or to remove, or says that the current days are right.
   - **The place.** The user chooses this project or the user setup.
3. Ask only for the answers that are missing:
   - The days. Show the current ones and ask whether to add Saturday and Sunday.
   - The place. Ask where to write. User setup applies to every project without its own override. Project setup writes the override in this working directory. If `source:` is already a project file, say that a user-level write will not change the days used here.
4. When you know both, write at once. Do not show a draft or ask for confirmation. Start from the days that `--show` printed, and change only the days that the user named. Run `python3 <scripts>/setup-cat-tracker.py --days <days>` with the complete list, such as `--days monday tuesday wednesday thursday friday saturday`. Do not use `--saturday` and `--sunday` alone, because they start from Monday to Friday. Add `--project` when the user chose this project. Add `--harness grok`, `--harness claude`, or `--harness cursor` when the runtime is known.
5. Show the list of the days and the path that the script printed.
6. If the output contains `warning: project override still wins`, say that this directory still uses the project file.

Each run rewrites the chosen file.
