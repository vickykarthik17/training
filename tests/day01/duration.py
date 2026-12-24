from dataclasses import dataclass


class DurationError(ValueError):
    """Raised when a duration value is invalid."""


@dataclass(frozen=True, slots=True)
class Duration:
  
    millis: int

    def __post_init__(self) -> None:
        if isinstance(self.millis, bool) or not isinstance(self.millis, int):
            raise DurationError("Duration must be an integer")

        if self.millis < 0:
           raise DurationError("Duration cannot be negative")