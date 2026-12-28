"""What the runner has to know about this repository."""

from harnesses import Limits, Model, Plugin

PLUGINS = (
    Plugin(
        "ct",
        root=".",
        files=(".claude-plugin", "skills", "scripts"),
        cases="evals/cases",
    ),
)
MODELS = {
    "claude-code": Model("sonnet", "medium"),
    "grok-build": Model("grok-4.7", "medium"),
}
MAIN_BRANCH = "main"
# For one session: dollars in Claude Code, turns in Grok Build.
LIMITS = Limits(usd=1.0, turns=60)
BUDGET = 5.0  # for each branch, in USD
RUN_COST = 0.08  # the average of the first 27 runs, until there are saved runs
# The skills can write ~/.claude/cat-tracker-setup.md. The runner cannot watch ~/.claude,
# because Claude Code changes it in every session. The checks of setup-cat-tracker look
# for the command that writes that file.
HOME_DIRECTORIES = ()
PROJECT_NAME = "bakery"
UNWATCHED_FILES = ()
