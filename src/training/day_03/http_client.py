import time

import httpx

from training.day_03.jitter import retry_delay


def fetch_order(url: str, total_budget: float = 10.0) -> httpx.Response:
    deadline = time.monotonic() + total_budget
    attempt = 1

    with httpx.Client() as client:
        while True:
            remaining = deadline - time.monotonic()

            if remaining <= 0:
                raise TimeoutError("Overall deadline exceeded")

            timeout = httpx.Timeout(
                connect=min(2.0, remaining),
                read=min(5.0, remaining),
                write=min(3.0, remaining),
                pool=min(1.0, remaining),
            )

            try:
                return client.get(url, timeout=timeout)

            except (httpx.TimeoutException, httpx.ConnectError) as error:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("Overall deadline exceeded") from error

                time.sleep(min(retry_delay(attempt), remaining))
                attempt += 1