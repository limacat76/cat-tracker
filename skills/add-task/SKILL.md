---
name: add-task
description: Adds one or more tasks or dated reminders to a Cat-Tracker workday through the tracker script. Use when the user asks to add a task, append work to today, be reminded of something on a date, record work that is already done, or run add-task.
---

# add-task

Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.

Add tasks to the open day of a stream. A task is something to do now, or a [reminder](#reminders).

## Steps

1. Find the open day of the stream. If no day is open, create one with `python3 <scripts>/start-tracker.py --context <stream path> --text "<short text>"`, without `--day`. The script chooses the day. The new day already contains the task. Add only its steps, if it has any.
2. Run `python3 <scripts>/add-task.py --workday <file> --text "<short text>"`. Repeat `--text` for more than one task.
3. `--text` contains only the text of the task, without a number. The script writes the number.
4. After each `--text`, pass `--in` and `--out` with the files that the user named for that task.
5. If a task is already finished, pass `--done` after its `--text`. The script writes it as `- [x]`. `--done` applies only to the `--text` before it.
6. To add steps under a task, pass `--parent <n>`, with the number written in the line of that task.
7. To insert at a position, pass `--at <n>`. Several `--text` values enter in order from that position.

The script refuses a closed day. The error names the open day of the stream, if there is one. Write the task there. If there is none, create the day as in step 1.

Examples:

```text
python3 <scripts>/add-task.py --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
python3 <scripts>/add-task.py --workday JIRA-910623/2026-12-28.md --text "wash the hippo" --done --text "walk the goldfish"
```

## Writing rules

| Case | How to write it |
| --- | --- |
| Several actions in one request | One task for each action |
| A condition, such as "after the merge request lands" | One task, with the actions that depend on it as steps |
| A task of a plan | The skill to use and the task number in the text, the plan in `in:` |
| A text that is somewhere else, such as a comment, a message, or a page | Its id or its link |

```markdown
- [ ] 1: after the merge request lands
  - [ ] 2: run task 11 of the plan with the tdd skill in: `plan.md`
  - [ ] 3: answer comment 1852697
```

## Reminders

A reminder is a task with a date, such as "remind me on Monday to call Gertie". Write the full date in parentheses at the end of the text. Turn "Monday" into that date.

```markdown
- [ ] 1: wash the hippo
- [ ] 2: call Gertie (2027-01-04)
```

- A reminder is always a top-level task. Do not pass `--parent`.
- Reminders stay at the end of the list. Add a reminder without `--at`.
- Add every other top-level task above the reminders. Pass `--at <n>` with the position of the first reminder among the top-level tasks.
