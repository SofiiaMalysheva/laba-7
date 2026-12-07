from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram import F
from aiogram.types import Message
from aiogram.enums import ParseMode

dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привіт! Я Echo Bot 🤖\n"
        "Надішли мені повідомлення, і я його повторю!"
    )


@dp.message(F.text)
async def echo(message: Message):
    await message.answer(message.text)
