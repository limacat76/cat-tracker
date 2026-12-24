---
name: setup-cat-tracker
description: Writes the user working-day setup for Cat-Tracker. Use when the user asks to set working days, include Saturday or Sunday, or run setup-cat-tracker.
---

# setup-cat-tracker

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Write the working-day file. The default is Monday to Friday. Holidays are ignored.

## Steps

1. Run `python3 <scripts>/setup-cat-tracker.py --show` and read the current days and the `source:` line.
2. If `source:` is `default`, propose Monday to Friday.
3. Ask whether to add Saturday and Sunday.
4. Show the draft list, one English day name per line.
5. Ask where to write. User setup applies to every project without its own override. Project setup writes the override in this working directory. If `source:` is already a project file, say that a user-level write will not change the days used here.
6. After the user confirms the days and the place, run `python3 <scripts>/setup-cat-tracker.py`. Add `--saturday` and `--sunday` only when chosen. Add `--project` when the user chose this project. Add `--harness grok`, `--harness claude`, or `--harness cursor` when the runtime is known.
7. If the output contains `warning: project override still wins`, say that this directory still uses the project file.

Each run rewrites the chosen file. A missing or empty file means Monday to Friday.
