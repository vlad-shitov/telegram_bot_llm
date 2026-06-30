import asyncio
import logging

from app.bot.dispatcher import bot, dp

logging.basicConfig(level=logging.INFO)


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
