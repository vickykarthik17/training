import random

def retry_delay(attempt: int) -> float:
    base = 1.0
    cap = 10.0

    max_delay = min(
        base * (2 ** (attempt - 1)),
        cap
    )

    return random.uniform(0, max_delay)