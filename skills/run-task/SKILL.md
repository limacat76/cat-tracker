---
name: run-task
description: "Runs one task of a Cat-Tracker workday: reads its input files, does the work, writes its out files, and checks it off. Use when the user gives a workday or a stream and a task to run, pastes a task from a workday, or runs /ct:run-task."
when_to_use: "Use it first, before you list or read any file, when the prompt has a dated file such as stream/2026-12-28.md and `- [ ]` lines, even after the command of another skill."
---

# run-task

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Run a task that is already in a workday. This skill says what to read, where to write, and when to check off. If the prompt or the text of the task names another skill, such as `poteto-mode` or `tdd`, that skill says how to do the work.

The user gives the workday and the line of the task, or the workday and the number of the task:

```text
JIRA-910623/2026-12-28.md
- [ ] 48: morto che parla
```

```text
/ct:run-task JIRA-910623/2026-12-28.md 48
```

## Steps

1. Read [ct-mode](../ct-mode/SKILL.md), which says where `<scripts>` is, and [workday-format.md](../ct-mode/references/workday-format.md), which explains the lines of a workday and says where each result goes.
2. Run `python3 <scripts>/show-tasks.py --workday <file>` and find the task with [Which task](#which-task).
3. Read the `in:` files of the task and of the steps that you will run. Read no other file of the stream, and do not list its directory. The paths are relative to the directory of the workday.
4. Do the work, and write the results to the `out:` files.
5. Check off each step as soon as it is finished and verified, with `python3 <scripts>/check-task.py --workday <file> --task <n>`. Leave [skipped and blocked steps](#skipped-and-blocked-steps) open. A step whose condition did not occur is skipped, not finished.
6. Check off the task when all its steps are checked. If it has no steps, check it off when it is finished and verified.
7. Report the result, the files that you wrote, and the steps that are still open, with the reason for each one.

## Which task

| The user gives | What to do |
| --- | --- |
| A line with a number, with or without the colon | Use the box with that number. If the text of that box is different, stop and ask |
| A line without a number, or only the text | Look for the text in the boxes that `show-tasks.py` prints |
| Several lines | Run only the pasted lines, in their order. This includes a task pasted with only some of its steps |
| A stream instead of a workday | Use the open day of the stream |
| Only the workday or the stream | Show the open boxes and ask which one to run |

The number can be the number of a task with steps, or of one step.

- For a task with steps, run all its open steps, in order.
- For one step, run only that step. Read the line of the task that contains it for context.

Before you start, check these two cases:

- **The day is closed.** The first line has `⭐️`. Stop, say so, and name the open day of the stream, if there is one.
- **The task is already `- [x]`.** Do not do it again, and say so. To run it again, the user first asks you to reopen it.

If the user checks off the task while you work, finish it and say so in the report.

## Skipped and blocked steps

A skipped or blocked step stays `- [ ]`. The task that contains it stays `- [ ]` too.

- A step is skipped when it depends on a condition that did not occur, such as "if a pipeline fails, find the cause".
- A step is blocked when it cannot be done now, for example because an `in:` file is missing.
