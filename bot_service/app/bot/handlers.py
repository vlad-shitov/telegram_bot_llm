import logging
from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from app.core.jwt import decode_and_validate
from app.infra.redis import get_redis
from app.tasks.llm_tasks import llm_request

logger = logging.getLogger(__name__)

router = Router()

TOKEN_KEY_PREFIX = "token:"


def _token_key(user_id: int) -> str:
    return f"{TOKEN_KEY_PREFIX}{user_id}"


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Привет! Для работы отправьте токен командой:\n"
        "`/token <ваш_JWT_токен>`",
        parse_mode="Markdown",
    )


@router.message(Command("token"))
async def cmd_set_token(message: Message) -> None:
    if not message.from_user or not message.text:
        return

    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.answer(
            "Использование: `/token <ваш_токен>`",
            parse_mode="Markdown",
        )
        return

    token = parts[1].strip()
    try:
        decode_and_validate(token)
    except ValueError as e:
        await message.answer(
            f"Ошибка: {e}. Пожалуйста, авторизуйтесь через Auth Service."
        )
        return

    try:
        redis = get_redis()
        await redis.set(_token_key(message.from_user.id), token)
    except Exception as e:
        logger.error("Redis error while saving token: %s", e)
        await message.answer(
            "Ошибка подключения к хранилищу. Попробуйте позже."
        )
        return

    await message.answer(
        "Токен успешно сохранён. Теперь вы можете отправлять запросы."
    )


@router.message(~F.command & F.text)
async def handle_user_text(message: Message) -> None:
    if not message.from_user or not message.text:
        return

    try:
        redis = get_redis()
        token = await redis.get(_token_key(message.from_user.id))
    except Exception as e:
        logger.error("Redis error while reading token: %s", e)
        await message.answer(
            "Ошибка доступа к хранилищу. Попробуйте позже."
        )
        return

    if not token:
        await message.answer(
            "Доступ запрещён. Токен не найден.\n"
            "Пожалуйста, авторизуйтесь через Auth Service и отправьте `/token <JWT>`",
            parse_mode="Markdown",
        )
        return

    try:
        decode_and_validate(token)
    except ValueError as e:
        await redis.delete(_token_key(message.from_user.id))
        await message.answer(
            f"Токен недействителен: {e}. Пройдите авторизацию заново."
        )
        return

    await message.answer("Запрос принят в обработку. Ожидайте ответ...")
    llm_request.delay(message.chat.id, message.text)
