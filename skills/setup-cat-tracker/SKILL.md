---
name: setup-cat-tracker
description: Writes the user working-day setup for Cat-Tracker. Use when the user asks to set working days, include Saturday or Sunday, or run setup-cat-tracker.
---

# setup-cat-tracker

Write the working-day file. Default is Monday to Friday. Holidays are ignored.

Stay in the working directory. Call the script by its path under this skill directory. Do not `cd` into the skill directory.

## Steps

1. Run `python3 <this skill directory>/../../scripts/setup-cat-tracker --show` and read the current days and the `source:` line.
2. If `source:` is `default`, propose Monday to Friday.
3. Ask whether to add Saturday and Sunday.
4. Show the draft list, one English day name per line.
5. Ask where to write. User setup applies to every project without its own override. Project setup writes the override in this working directory. If `source:` is already a project file, say that a user-level write will not change the days used here.
6. After the user confirms the days and the place, run `python3 <this skill directory>/../../scripts/setup-cat-tracker`. Add `--saturday` and `--sunday` only when chosen. Add `--project` when the user chose this project. Add `--harness grok`, `--harness claude`, or `--harness cursor` when the runtime is known.
7. Show the script output. If it contains `warning: project override still wins`, say that this directory still uses the project file.

Re-running the skill rewrites the chosen file. A missing, empty, or never-written setup means Monday to Friday.
