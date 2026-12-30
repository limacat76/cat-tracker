# Review rules from AGENTS.md

> Remove `df-docs/` before the pull request. These documents are the working design, not the product documentation.

> You can implement this in a new local worktree that starts from `design/agents-review-rules`. Merge the code back into `design/agents-review-rules`, and open the pull request from there.

`AGENTS.md` tells the implementer what to do before a change, and three review rules find what was skipped. The README keeps only what the users of the plugin need, and says where the rest is.

1. [agents-and-readme.md](agents-and-readme.md): the new `AGENTS.md`, the place of `EVALS.md`, the README, and the test of the links
2. [review-rules.md](review-rules.md): what the three rules check, and where they stay
3. [open-questions.md](open-questions.md)

## For the implementer

- When these documents do not specify something, do not stop to ask the user. Prove that your choice works, or implement the simplest solution. Report each choice at the end.
- Do not read the rules before the end of the implementation. If a choice looks strange or something seems to be missing, look for the reason in the file names of the rules, in `df-docs/rules/`, `.duck-flamingo/rules/`, and `~/.duck-flamingo/rules/Cat-Tracker-Skills/`. Open only the file that answers your question, and name its code in your answer.
- Before you remove `df-docs/` and open the pull request, run `/df:df-grade`. The user wants CT-2, CT-3, and CT-4 in the shared level: they are part of this change. Confirm it with the user, then move them.
