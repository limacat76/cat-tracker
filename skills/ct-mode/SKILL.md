---
name: ct-mode
description: Works on Cat-Tracker streams for the rest of the chat and holds the rules that the other Cat-Tracker skills share. Use when the user runs /ct:ct-mode, asks for Cat-Tracker, gives a workday file and a task to run, or asks to check off or reopen a task, move or reorder a task, add an in or out file to a task, or merge open workdays. The other Cat-Tracker skills read this file first.
---

# ct-mode

Cat-Tracker keeps a directory for each stream of work. Each workday is a file `<stream>/YYYY-MM-DD.md`, and the first line of an open day has `😺`. You change those files through scripts.

If another skill sent you here, skip [Start](#start). Apply the rules and go back to that skill.

If a workday sent you here, or the user already named the task to run, skip [Start](#start) too. Read [run-task](../run-task/SKILL.md) now, before you read another file of the stream or start the work, and follow its steps. It says which files to read and which boxes to check off.

## Scripts

`<scripts>` is the directory `../../scripts` relative to the directory of this file. It is next to `skills/`, not inside it: if this file is `/x/skills/ct-mode/SKILL.md`, `<scripts>` is `/x/scripts`. In every command, write out the full absolute path of `<scripts>`. Do not put the path in a shell variable, because the user's command permissions do not match a variable.

## Start

Do this when the user runs `/ct:ct-mode`.

1. Run `python3 <scripts>/find-open-days.py`.
2. Show the open streams.
3. If there is more than one, ask which one to work on, and wait for the answer. If there is none, say so and offer to start one.

For the rest of the chat, turn the user's requests into the commands in [From request to command](#from-request-to-command). Check off a task when you have finished and verified it. Add, postpone, merge, and close only when the user asks.

## Rules

- **Directory.** Stay in the working directory and call the scripts by path. Do not use `cd`, not even to the working directory. You are already there. When the shell is in another directory, for example in a code repository, pass the absolute path of the workday in `--workday`.
- **Changes.** Change a workday only through the scripts. The user may edit it by hand.
- **Stream.** Streams are in the working directory or below it. Do not search anywhere else. `--context` is the stream path, or the slug when it is unambiguous. If the stream is unclear, ask the user for the path.
- **Numbers.** Each task and each step has a number, written in its line: `- [ ] 48: morto che parla`. `--task` and `--parent` take that number. Get it from the line that the user pasted, from `show-tasks.py`, or from the boxes that the last script printed. Do not count the lines. If you did other work after that, run `show-tasks.py` again, because the user may have edited the workday.
- **Position.** `--at` and `--parent` follow the same rules in `add-task.py` and `move-task.py`. `--at <n>` is the position among siblings, counted from 1. It is not the number of a task. Without `--at`, the task goes last. With `--parent <n>`, the siblings are the steps of that task. Without `--parent`, they are the top-level tasks. A moved task leaves its old position first, and its steps move with it.
- **Moves.** Move tasks yourself with `move-task.py`. Do not leave a move to the user.
- **Reminders.** A task whose text ends with a date in parentheses, such as `call Gertie (2027-01-04)`, is a reminder. Do not do it before that date.
- **Future activities.** Do not open `future-activities.md` or `future-activities/` during current work.
- **Search.** To find the files of a stream, list its directory. Git usually ignores streams, and search tools based on ripgrep skip ignored files.
- **Result.** Show the user the message of the script. The numbered boxes after the message are for you. Show them when the user asks for them.

## From request to command

| Request | Command |
| --- | --- |
| Start a stream | skill [start-tracker](../start-tracker/SKILL.md) |
| Run a task | skill [run-task](../run-task/SKILL.md) |
| Add tasks or steps | skill [add-task](../add-task/SKILL.md) |
| Add a task that is already finished | skill [add-task](../add-task/SKILL.md), with `--done` after its `--text` |
| Import tasks from files | skill [import-task](../import-task/SKILL.md) |
| Postpone work | skill [postpone-task](../postpone-task/SKILL.md) |
| Close the day | skill [close-day](../close-day/SKILL.md) |
| See the open days | skill [find-open-days](../find-open-days/SKILL.md) |
| Choose the working days | skill [setup-cat-tracker](../setup-cat-tracker/SKILL.md) |
| Check off a task | `python3 <scripts>/check-task.py --workday <file> --task <n>` |
| Reopen a task that is checked off | `python3 <scripts>/check-task.py --workday <file> --task <n> --reopen` |
| Show the numbered boxes | `python3 <scripts>/show-tasks.py --workday <file>` |
| Move a task | `python3 <scripts>/move-task.py --workday <file> --task <n>`, with `--at <n>` and `--parent <n>` when needed |
| Add an `in:` file | `python3 <scripts>/add-in.py --workday <file> --task <n> --in <file>` |
| Add an `out:` file | `python3 <scripts>/add-out.py --workday <file> --task <n> --out <file>` |
| Merge the open days of a stream | `python3 <scripts>/merge-days.py --context <stream>`, after the user says yes |

The shape of a workday, and what to read and write while you run a task, are in [references/workday-format.md](references/workday-format.md).
