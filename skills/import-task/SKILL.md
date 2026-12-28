---
name: import-task
description: Imports tasks written in free form from a file or a directory into a Cat-Tracker stream, without duplicates, and marks each imported file with a star. Use when the user asks to import tasks, to turn notes or checklists into a tracker, or to run import-task.
---

# import-task

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step. Then read [add-task](../add-task/SKILL.md). Its writing rules and its rules for reminders apply to every imported task.

Read tasks written in free form and write them to a stream. You interpret the files. The scripts write the workdays.

The user names a file, or a directory with an optional name pattern:

```text
/ct:import-task Tickets/ "*-handoff.md"
```

## Steps

1. Find the files with [Which files](#which-files).
2. Find the stream of each file with [Which stream](#which-stream).
3. For each stream, read all its workdays, closed ones included. Then choose the entries with [Which entries](#which-entries).
4. Write the tasks with [Write the tasks](#write-the-tasks).
5. Re-read the workday. For each file, check that every entry that passes is in a workday of the stream.
6. Put the star on each file that passes the check, with [Mark the file](#mark-the-file). If an entry is missing, leave the file without a star and say so.
7. Give the [report](#report).

## Which files

- With a directory and a pattern, take the files that match, subdirectories included.
- With a directory and no pattern, list the text files that contain `- [ ]` lines, subdirectories included. Ask the user which ones to import, and wait for the answer.
- Leave out Cat-Tracker workdays, `future-activities.md`, `future-activities/`, hidden directories, and `node_modules`. A workday has a first line `<slug> - <YYYY-MM-DD> - <icon>`. The name of the file alone does not make it a workday.

The first line of a file says whether to import it. If the file starts with a metadata block between `---` lines, the first line is the first line of text after the block.

| First line | What to do |
| --- | --- |
| Contains `🐶` | Import the file |
| Contains `⭐` or `⭐️` | Skip the file and leave it as it is |
| Contains neither | Import the file |

## Which stream

With a directory, each folder that contains imported files is a stream. The workday goes in that folder, and all the files of the folder go in the same workday.

With one file, use the first of these that applies:

1. The stream that the user named in the command.
2. The folder of the file, if it already contains a Cat-Tracker workday.
3. The stream that the user names when you ask.

The tasks go in the open day of the stream, even when it is not today. If no day is open, `start-tracker.py` creates one.

## Which entries

- `- [ ]` entries pass, with the groups that contain them. `- [x]` entries and notes stay in the file.
- Only the open children of a group pass, at every level. A group whose children are all `- [x]` is finished, even if its own box is `- [ ]`.
- In a file without checkboxes, make the tasks from the actions in the text that are still to do.
- An entry that is in several files passes once. If it is `- [ ]` in one file and `- [x]` in a newer one, the newer file wins. The newer file has the later date in its name or in its first line. Without a date, use the time of the last change.
- Skip an entry that is already in a workday of the stream, open or closed, done or not.
- A question that waits for an answer is not a task. Keep it for the report.

Two entries are the same when they have the same text and the same group. Ignore the number of the task, and differences in case, spaces, and paths.

## Write the tasks

Write out the path of the stream directory in `--context`. A slug alone creates a new directory in the working directory.

- If the stream has no open day, run `python3 <scripts>/start-tracker.py --context <stream path> --text "<short text>"` without `--day`. The script chooses the day. Repeat `--text` for each top-level task.
- If the stream has an open day, run `python3 <scripts>/add-task.py --workday <file> --text "<short text>"`.
- Add the children of a group with `--parent <n>`. If the group is already in the open day, add the new children under it.

When an entry names a file to read, pass that file with `--in` and take it out of the text. Write the path relative to the stream directory. Leave an absolute path as it is. For a stream in `Tickets/JIRA-910623/`:

```markdown
before: - [ ] check the commits listed in Tickets/JIRA-910623/commit-context.md
after:  - [ ] check the commits listed in: `commit-context.md`
```

## Mark the file

Edit only the first line of the imported file. Do not ask for confirmation. Replace `🐶` with `⭐`. If there is no `🐶`, add ` ⭐` at the end of the line.

| First line | After |
| --- | --- |
| `# JIRA-910623 — 2026-12-17 · 🐶` | `# JIRA-910623 — 2026-12-17 · ⭐` |
| `# Things to do` | `# Things to do ⭐` |

The file stays where it is. A later import skips it. To import it again, the user removes the star.

## Report

For each stream, show the workday, the number of tasks added, and the number of tasks skipped because they were already there. Then list the files skipped because of the star. Then list the questions that wait for an answer, grouped by file.
