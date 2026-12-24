from unittest.mock import patch

import httpx

from training.day_03 import http_client


def test_fetch_order_retries_connection_error() -> None:
    calls = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        if calls == 1:
            raise httpx.ConnectError("connection failed", request=request)
        return httpx.Response(200, text="ok", request=request)

    client = httpx.Client(transport=httpx.MockTransport(handler))

    with (
        patch("httpx.Client", return_value=client),
        patch("training.day_03.http_client.retry_delay", return_value=0.0),
    ):
        response = http_client.fetch_order("https://example.test")

    assert response.status_code == 200
    assert response.text == "ok"
    assert calls == 2
