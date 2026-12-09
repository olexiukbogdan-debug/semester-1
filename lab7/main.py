import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher, types
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

dispatcher = Dispatcher()


@dispatcher.message()
async def echo(message: types.Message) -> None:
    if message.text:
        await message.answer(message.text)


async def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError(
            "BOT_TOKEN is not set. Add your Telegram bot token to lab7/.env."
        )

    bot = Bot(token=token)
    async with bot:
        await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
