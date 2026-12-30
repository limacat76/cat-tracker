> For the reviewer of a pull request, and for whoever looks for the reason of a choice. Do not copy this text into the design.

Type: why
Rule: Ruff finds nothing to report and nothing to format on the last commit of the branch, with the version that `AGENTS.md` gives.
Check: extract the last commit of the branch into a temporary directory, with `git archive <commit> | tar -x -C <directory>`. In that directory, run the two Ruff commands of `AGENTS.md`, and add `--check` to `format`. Both end without an error.
