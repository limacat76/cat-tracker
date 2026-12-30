# Use Cat-Tracker

Cat-Tracker keeps a to-do list, day by day, in plain text files. You tell the agent what you want, in your own words. The agent updates the list.

Python 3.10 or later is required.

## Three terms

- A **stream** is one line of work, for example `amici-animali`. It is a directory in the folder where you are working.
- A **workday** is one file in that stream, for example `amici-animali/2026-12-19.md`.
- The cat icon `😺` marks an open day. The star `⭐️` marks a closed day.

The file format is in [format.md](format.md).

## A day from start to close

### 1. Create the stream

Say, for example: create a tracker `amici-animali` with wash the hippo and walk the goldfish.

The agent creates today's workday:

```markdown
amici-animali - 2026-12-19 - 😺

- [ ] 1: wash the hippo
- [ ] 2: walk the goldfish
```

The number in front of a task is its name in that workday. See [Task numbers](#task-numbers).

Name at least one task. An empty stream cannot be created. To start on another date, name that date.

A stream has one open day at a time. If the stream already has an open day, the agent adds the tasks there.

Git ignores the new stream, because its directory contains a `.gitignore` with `*`. To version the stream, delete that `.gitignore`. No script writes it again.

**Warning.** `git worktree remove` and `git clean -fdX` delete ignored streams without asking.

### 2. Add work as it comes up

Say: add make Gertie the goose fly in the oven.

The new task goes at the end of the list. To put it elsewhere, say so, for example: put it first.

If the work is already finished, say so: add wash the hippo, already done. The agent writes the task with its box checked.

To be reminded of something on a date, say: on Monday remind me to call Gertie. The reminder stays at the end of the list, with its date, and the agent does not do it before that date:

```markdown
- [ ] 2: walk the goldfish
- [ ] 4: call Gertie (2027-01-04)
```

### 3. Give a task to the agent

Paste the path of the workday and the line of the task:

```text
amici-animali/2026-12-19.md
- [ ] 1: wash the hippo
```

The agent reads the `in:` files of the task, does the work, writes the `out:` files, and checks the task off. You can put the command of another skill in front, for example `/poteto-mode`. That skill then says how to do the work.

You can also name the task by its number: `/ct:run-task amici-animali/2026-12-19.md 1`.

To run only some steps of a task, paste only their lines.

Use a new chat for each task. The workday and the `out:` files are enough to start again. Each request reads the whole chat again, so the same request costs more in a long chat than in a new one.

If a step cannot be done, or depends on a condition that did not occur, the agent leaves it open and tells you why. The task that contains it stays open too.

### 4. Check off finished work

Say: I washed the hippo, check it off.

A description is enough. You do not need the exact task text. You can name more than one action, for example: I walked the goldfish, and postpone Gertie's task.

To open a box again, say: reopen wash the hippo. The agent does not do a checked task again until you reopen it. On a task with steps, only the box of the task opens. The boxes of its steps stay as they are.

### 5. Postpone work that is not for now

Say: postpone Gertie's task, she behaved.

The task leaves the workday and goes into the stream's future activities, with the reason you gave. The agent does not resume it unless you ask.

Postpone is not delete. To remove a postponed activity, delete its line from `future-activities.md` and its file from `future-activities/` by hand.

### 6. Close the day

Say: close the day.

The workday gets the star. Unfinished tasks move to the next working day. Finished tasks stay. If every task is done, no new workday is created.

If today has no open day, the agent closes the days that you left open, and tells you their dates.

If you close a day late, unfinished tasks move to today, not to a day in the past. If today is already closed or is not a working day, they move to the next working day.

If more than one stream is open, name the stream: close the day for `amici-animali`.

### 7. The next day, start here

Ask: are there days with the cat icon?

The agent lists streams that have an open workday in the folder where you are working.

## Work with steps

A task can hold steps.

Say: add "test the audio plugin on Fedora 5.2", with these steps: take the old P90 down from the attic, check the plug, launch the player.

You can add more steps later.

Say: add a step to compile the player and a step to burn the CD.

New steps go at the end, so here launch still sits before compile. To fix the order, say: move launch the player to the end. I have not compiled or burned the CD yet.

If you close the day in the middle of that work, the task splits. The closed day keeps the finished steps. `[-]` means the task continues on another day:

```markdown
- [-] 1: test the audio plugin on Fedora 5.2
  - [x] 2: take the old P90 down from the attic
  - [x] 3: check the plug
  - [x] 5: compile the player
```

The new workday holds the remaining steps:

```markdown
- [ ] 1: test the audio plugin on Fedora 5.2
  - [ ] 6: burn the CD
  - [ ] 4: launch the player
```

Check a task and its steps separately. When the last step is done, ask to check the parent task too.

## Task numbers

Each task and each step has a number in front of its text. The scripts write it. The number does not change when you add, move, or delete other tasks, so the numbers can have gaps and can be out of order.

You can edit the list by hand. A line that you write without a number gets one the next time a script uses the workday. If you copy a line and change its text, the copy gets a new number.

A task that moves to the next day keeps its number, unless the next day already uses it. A workday from an older version gets its numbers the first time a script uses it.

## Import tasks from files

If you have tasks in notes or checklists, the agent can move them into a stream. Name a file, or a directory with an optional name pattern:

```text
/ct:import-task Tickets/ "*-handoff.md"
```

With a directory, each folder that contains imported files becomes a stream, and its workday goes in that folder. If you give no pattern, the agent lists the files that contain open checkboxes and asks which ones to import. With one file, the agent asks for the stream if it cannot tell which one you want.

Only unfinished tasks are imported. A task that is already in the stream is not added again. Questions that wait for an answer do not become tasks. The agent lists them at the end.

After the import, the agent puts a star `⭐` on the first line of the file. The file stays where it is, and the next import skips it. To import it again, remove the star. A file with `🐶` on the first line, or with no icon, is imported.

## Choose working days

With no setup, working days are Monday to Friday. Closing Friday moves unfinished work to Monday. Holidays are ignored.

Ask the agent to run setup, for example: include Saturday and Sunday.

Name the days and the place together, and the agent writes the file at once. If one of the two is missing, the agent asks for it. The place is one of these:

- **This project.** The choice applies only in the folder where you are working.
- **User level.** The choice applies in every project that has no setup of its own.

If both exist, the project setup wins. To see which days are active and which file they come from, ask: what are my working days, and which file do they come from?

## What to say

A sentence is usually enough. In Claude Code you can also type the skill command.

| You want to | Say, for example | Command |
| --- | --- | --- |
| Work on a stream for the whole chat | "let's use Cat-Tracker" | `/ct:ct-mode` |
| Start a line of work | "create a tracker amici-animali with…" | `/ct:start-tracker` |
| Add tasks or steps | "add…" | `/ct:add-task` |
| Run a task | paste the workday path and the line of the task | `/ct:run-task` |
| Import tasks from files | "import the tasks in Tickets/" | `/ct:import-task` |
| Check off a task | "I compiled the player, check it off" | none, just ask |
| Reopen a task | "reopen wash the hippo" | none, just ask |
| Change the order | "move launch to the end" | none, just ask |
| Postpone | "postpone…" | `/ct:postpone-task` |
| Close the day | "close the day" | `/ct:close-day` |
| See what is open | "are there days with the cat icon?" | `/ct:find-open-days` |
| Choose working days | "include Saturday and Sunday" | `/ct:setup-cat-tracker` |

You can also open the workday file and check, add, or reorder by hand. Leave the "Agent instructions" block at the bottom as it is. The agent uses it.

## Name files on a task

A task can name files to read and files to write.

Say: wash the hippo, read `care.md`, and write the report in `report_lavaggio_ippopotamo.md`.

On the workday that looks like this:

```markdown
- [ ] 1: wash the hippo in: `care.md` out: `report_lavaggio_ippopotamo.md`
```

You can omit the space after `in:` or `out:`. You can put commas between the files. These two lines name the same inputs:

```markdown
- [ ] 6: listen in:`a.md`,`quack.mp3`,`quake_for_real_dude.exe`
- [ ] 6: listen in: `a.md`, `quack.mp3`, `quake_for_real_dude.exe`
```

Put the files at the end of the line. If other words follow them, the agent reads the whole line as text.

`in:` names files the agent reads for that task.

`out:` names files that stay with the workday and the current stream. Use it for a report, an analysis, or another note that belongs to this stream.

Do not put a file on `out:` when that file becomes part of a codebase. Commit that file in the codebase. For example, plugin docs such as `docs/usage.md` stay in the repo. They are not `out:` files.

The format details are in [format.md](format.md).

## If something looks wrong

**The work finished on Sunday.** Sunday is one of your working days. Change the working days, or name the day when you close: close the day and move everything to Monday.

**The agent says the chosen day is not a working day.** Work cannot move onto a day outside the setup. Pick another day, or add that day to the setup.

**A stream has more than one open workday.** This happens when older days were not closed. The agent offers to merge them. If you agree, unfinished tasks go into one workday and the other days close.

**A stream does not appear in the open list.** The search starts in the folder where you are working. Check that you are in the right folder, or tell the agent where to search. The search skips `node_modules` and directories whose name starts with a dot.

**You updated the plugin, but the agent still behaves as before.** Open a new session. The current session can still use the old instructions.
