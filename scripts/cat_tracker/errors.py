class TrackerError(Exception):
    """A user-facing command failure."""


class NotAWorkdayError(TrackerError):
    """A dated file that does not start with a Cat-Tracker headline."""
