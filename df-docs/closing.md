# Closing a day

## Which day closes

**Requirement.** Without `--day`, `close-day.py` chooses the day in this order:

| Open days of the stream | What it closes |
|---|---|
| Today is open | Today |
| Today is not open, and one day before today is | That day |
| Today is not open, and several days before today are | Nothing. It names the dates |
| Only days after today are open | Nothing. It names the date |
| None | Nothing |

**Why.** A stream has one open day at a time, so "close the day" has one meaning. After a normal close, the open day is the next one, and a second close by mistake would move the work forward again.

**Requirement.** When it closes nothing, the script prints one line and ends with exit code 1:

```text
demo has several open days: 2026-12-17, 2026-12-18; pass --day, or merge them
demo has no open day until 2026-12-31; pass --day to close it
demo has no open day
```

## The list of the open days

**Requirement.** `find-open-days.py` prints the date also for a stream with one open day, such as `demo 2026-12-28`.

**Why.** Without the date, the agent assumes that the open day is today.

## The skill

**Requirement.** The steps of `skills/close-day/SKILL.md` describe this choice. `--day` is for a day that the user names, or for the cases where the script closes nothing.

**Requirement.** The skill says to name the closed day in the reply when it is not today, such as "I closed 28 December, not today". The script prints it: `closed 2026-12-28 -> 2026-12-30`.

**Why.** The script chooses the day, so the user has to see which one it was.

## The user guide

**Requirement.** "Close the day", in `docs/usage.md`, says: "If today has no open day, the agent closes the day that you left open, and tells you its date."
