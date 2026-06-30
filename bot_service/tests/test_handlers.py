from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest
from jose import jwt

from app.bot.handlers import cmd_set_token, handle_user_text
from app.core.config import settings


def _make_token() -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": "1",
        "role": "user",
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(hours=1)).timestamp()),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_alg)


def _make_message(text: str, user_id: int = 100, chat_id: int = 200) -> SimpleNamespace:
    user = SimpleNamespace(id=user_id)
    chat = SimpleNamespace(id=chat_id)
    message = SimpleNamespace(
        text=text,
        from_user=user,
        chat=chat,
        answer=AsyncMock(),
    )
    return message


@pytest.mark.asyncio
async def test_token_command_saves_token_in_redis(mock_redis) -> None:
    token = _make_token()
    message = _make_message(f"/token {token}")

    await cmd_set_token(message)

    saved = await mock_redis.get("token:100")
    assert saved == token
    message.answer.assert_awaited()


@pytest.mark.asyncio
async def test_text_without_token_does_not_enqueue_llm(mocker, mock_redis) -> None:
    delay_mock = mocker.patch("app.bot.handlers.llm_request.delay")
    message = _make_message("Привет")

    await handle_user_text(message)

    delay_mock.assert_not_called()
    message.answer.assert_awaited()
    assert "токен" in message.answer.await_args.args[0].lower()


@pytest.mark.asyncio
async def test_text_with_valid_token_enqueues_llm(mocker, mock_redis) -> None:
    token = _make_token()
    await mock_redis.set("token:100", token)
    delay_mock = mocker.patch("app.bot.handlers.llm_request.delay")
    message = _make_message("Как дела?")

    await handle_user_text(message)

    delay_mock.assert_called_once_with(200, "Как дела?")
    assert "принят" in message.answer.await_args.args[0].lower()
