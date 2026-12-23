
from dataclasses import dataclass


class DurationError(ValueError):
    """Raised when an invalid duration is supplied."""


@dataclass(frozen=True, slots=True)
class Duration:
    millis: int

    def __post_init__(self) -> None:
        if isinstance(self.millis, bool):
            raise DurationError("Boolean values are not allowed")

        if not isinstance(self.millis, int):
            raise DurationError("Duration must be an integer")

        if self.millis < 0:
            raise DurationError("Duration cannot be negative")
