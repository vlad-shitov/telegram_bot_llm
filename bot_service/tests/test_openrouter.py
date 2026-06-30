import httpx
import pytest
import respx

from app.core.config import settings
from app.services.openrouter_client import call_openrouter


@respx.mock
def test_call_openrouter_returns_message_content() -> None:
    route = respx.post(f"{settings.openrouter_base_url}/chat/completions").mock(
        return_value=httpx.Response(
            200,
            json={
                "choices": [
                    {"message": {"content": "Тестовый ответ LLM"}},
                ]
            },
        )
    )

    result = call_openrouter("Привет")

    assert result == "Тестовый ответ LLM"
    assert route.called
