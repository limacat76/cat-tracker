# Late close, working-day setup, and script paths

> Remove `df-docs/` before the pull request. These documents are the working design, not the product documentation.

> You can implement this in a new local worktree that starts from `design/pr5-defects`. Merge the code back into `design/pr5-defects`, and open the pull request from there.

This change corrects three defects that the evals of pull request #5 showed. "Close the day" works at the first command when the open day is not today, `setup-cat-tracker` writes the file as soon as it knows the days and the place, and the evals check that the agent does not put the path of the scripts in a variable.

1. [closing.md](closing.md): which day `close-day.py` closes, its messages, and the dates of `find-open-days.py`
2. [setup.md](setup.md): when `setup-cat-tracker` writes the file
3. [evals.md](evals.md): the check of the script paths, and the cases that change
4. [release.md](release.md): the version
5. [open-questions.md](open-questions.md)

## For the implementer

- When these documents do not specify something, do not stop to ask the user. Prove that your choice works, or implement the simplest solution. Report each choice at the end.
- Do not read the rules before the end of the implementation. If a choice looks strange or something seems to be missing, look for the reason in the file names of the rules, in `df-docs/rules/`, `.duck-flamingo/rules/`, and `~/.duck-flamingo/rules/Cat-Tracker-Skills/`. Open only the file that answers your question, and name its code in your answer.
- Before you remove `df-docs/` and open the pull request, run `/df:df-grade` and ask the user which rules to keep and where. Propose to keep at most the most important one.
