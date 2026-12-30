> For the reviewer of a pull request, and for whoever looks for the reason of a choice. Do not copy this text into the design.

Type: why
Rule: all the unit tests in `tests/` pass on the last commit of the branch, also when the branch changes no skill.
Reason: the repository has no CI that runs them, so nobody would see that a test fails. They also cover `scripts/` and `evals/`.
Check: extract the last commit of the branch into a temporary directory, with `git archive <commit> | tar -x -C <directory>`. In that directory, run `python3 -m unittest discover -s tests -p <file>` once for each `tests/test_*.py`, all at the same time. Each run ends with `OK`.
