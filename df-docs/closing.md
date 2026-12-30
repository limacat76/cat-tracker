# Closing a day

## Which day closes

**Requirement.** Without `--day`, `close-day.py` chooses the day in this order:

| Open days of the stream | What it closes |
|---|---|
| Today is open | Today |
| Today is not open, and one or more days before today are | All the days before today. Their unfinished tasks move to today, or to the next working day if today is closed or is not a working day |
| Only days after today are open | Nothing. It names the first one |
| None | Nothing |

**Why.** The user already asked to close, and closing the days that were left open loses nothing: finished tasks stay where they are, and unfinished ones move together. After a normal close, the open day is the next one, and a second close by mistake would move the work forward again.

**Requirement.** The script prints one line for each day that it closes, such as `closed 2026-12-28 -> 2026-12-30`.

**Requirement.** When it closes nothing, the script prints one line and ends with exit code 1:

```text
demo has no open day until 2026-12-31; pass --day to close it
demo has no open day
```

## The list of the open days

**Requirement.** `find-open-days.py` prints the date also for a stream with one open day, such as `demo 2026-12-28`.

**Why.** Without the date, the agent assumes that the open day is today.

## The skill

**Requirement.** The steps of `skills/close-day/SKILL.md` describe this choice. `--day` is for a day that the user names.

**Requirement.** The skill says to name the closed days in the reply when they are not today, such as "I closed 28 December, not today".

**Why.** The script chooses the days, so the user has to see which ones they were.

**Requirement.** The agent asks for no confirmation. When only a day after today is open, it says that today has no open day and names the next open one, such as "the next open day is 31 December". When no day is open, it says so.

## The user guide

**Requirement.** "Close the day", in `docs/usage.md`, says: "If today has no open day, the agent closes the days that you left open, and tells you their dates."
