> For the reviewer of a pull request, and for whoever looks for the reason of a choice. Do not copy this text into the design.

Type: why
Rule: a branch that changes the behavior of a skill, in the files of `skills/<skill>/`, also adds or changes a case in `evals/cases/<skill>.py`. An edit that changes no instruction, such as a typo, a link, or a renamed heading, needs no case. A branch that changes only `scripts/` needs none either, because the unit tests cover the scripts.
Reason: without a case that fails before the edit, nobody can see that a later edit breaks the new behavior.
Check: list the changed files with `git diff --name-only <target>...<commit> -- skills evals/cases`. For each `skills/<skill>/` in the list, read its diff. If it changes an instruction, `evals/cases/<skill>.py` is in the list too, and its diff is about the same behavior.
