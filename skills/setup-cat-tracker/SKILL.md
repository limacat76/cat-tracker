---
name: setup-cat-tracker
description: Writes the user working-day setup for Cat-Tracker. Use when the user asks to set working days, include Saturday or Sunday, or run setup-cat-tracker.
---

# setup-cat-tracker

Write the working-day file. Default is Monday to Friday. Holidays are ignored.

Stay in the working directory. Call the script by its path under this skill directory. Do not `cd` into the skill directory.

## Steps

1. Run `python3 <this skill directory>/../../scripts/setup-cat-tracker --show` and read the current days.
2. If no setup file exists, propose Monday to Friday.
3. Ask whether to add Saturday and Sunday.
4. Show the draft list, one English day name per line.
5. After the user confirms, run `python3 <this skill directory>/../../scripts/setup-cat-tracker`. Add `--saturday` and `--sunday` only when chosen. Add `--project` to write the project override. Add `--harness grok`, `--harness claude`, or `--harness cursor` when the runtime is known.

Re-running the skill rewrites the file. A missing, empty, or never-written setup means Monday to Friday.
