# Any indent in a workday

> Remove `df-docs/` before the pull request. These documents are the working design, not the product documentation.

> You can implement this in a new local worktree that starts from `design/consistent-indent`. Merge the code back into `design/consistent-indent`, and open the pull request from there.

The scripts read a workday with any indent, in spaces or tabs, find the level of each step, and write the file back with a uniform indent. The original request is [issue 6](https://github.com/limacat76/cat-tracker/issues/6), amended for usability.

## Documents

1. [indent.md](indent.md): how the scripts find the level of a line, and what they tell the user
2. [docs-and-tests.md](docs-and-tests.md): the text of `docs/format.md`, the unit tests, and the version
3. [open-questions.md](open-questions.md)

## For the implementer

When these documents do not specify something, do not stop to ask the user. Prove that your choice works, or implement the simplest solution. Report each choice at the end.
