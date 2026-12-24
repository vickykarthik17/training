import pytest


class Chatbot:
    def get_response(self) -> str:
        return "Real API response"


def test_chatbot(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_response(self: Chatbot) -> str:
        return "Fake API response"

    monkeypatch.setattr(Chatbot, "get_response", fake_response)

    bot = Chatbot()

    assert bot.get_response() == "Fake API response"
