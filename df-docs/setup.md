# When setup-cat-tracker writes the file

**Requirement.** The skill writes the file as soon as the user has said both the days and the place, also when both are in the first message. These answers are the confirmation.

**Why.** A wrong file is corrected by running the command again.

**Requirement.** The user has said the days when they name at least one day to add or to remove, or say that the current days are right. The change starts from the days that `--show` prints, and every day that the user does not name stays as it is. With Monday to Saturday active, "add Sunday" writes all seven days.

**Requirement.** If only one of the two is missing, the skill asks only for that one.

**Requirement.** After it writes, the skill shows the list of the days and the path of the file.

**Requirement.** "Choose working days", in `docs/usage.md`, says: "Name the days and the place together, and the agent writes the file at once."
