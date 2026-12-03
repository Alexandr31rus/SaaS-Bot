import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from config import TG_TOKEN

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(text="Привет!")


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Пока что бот не умеет ничего!")


@dp.message(F.text == "Привет!")
async def hello(message: Message):
    await message.reply("Как дела?")


@dp.message()
async def echo(message: Message):
    await message.answer("Это неизвестная команда.")


async def main():
    bot = Bot(token=TG_TOKEN)
    try:
        logger.info("Запуск бота")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Бот остановлен")
