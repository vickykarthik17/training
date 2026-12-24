import time
from enum import Enum


class State(Enum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"


class CircuitBreaker:
    def __init__(self, threshold=3, recovery_timeout=5):
        self.state = State.CLOSED
        self.failure_count = 0
        self.threshold = threshold
        self.recovery_timeout = recovery_timeout
        self.opened_at = None

    def allow_request(self):
        if self.state == State.OPEN:
            elapsed = time.monotonic() - self.opened_at

            if elapsed >= self.recovery_timeout:
                self.state = State.HALF_OPEN
                return True

            return False

        return True

    def record_success(self):
        self.failure_count = 0
        self.state = State.CLOSED
        self.opened_at = None

    def record_failure(self):
        self.failure_count += 1

        if self.state == State.HALF_OPEN:
            self.open_circuit()
        elif self.failure_count >= self.threshold:
            self.open_circuit()

    def open_circuit(self):
        self.state = State.OPEN
        self.opened_at = time.monotonic()