# Open questions

## Does the script tell the user when it had to guess a level?

When a line is indented less than the line before it and matches no open level, the script chooses the level. The script can correct the indent silently, or also show the result so that the user can confirm it.

**Requirement.** The script corrects the file and prints one line for each of these tasks, before the numbered boxes:

```text
the indent of task 5 matched no level: "ubriaco" is now a step of task 4, "ciao"
```

The agent already shows the user the message of a script, so the skills stay as they are. If the level is wrong, `move-task.py` corrects it.
