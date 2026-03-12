import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = "8419190101:AAHdmZ6HzFWsWbtbn9dY-gE4bWwHK4qnR88"

bot = Bot(token=TOKEN)
dp = Dispatcher()


def keyboard_1():
    inline = InlineKeyboardBuilder()
    inline.button(text="Zakaz qiling", callback_data="tolov")
    return inline.as_markup()


@dp.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "Xush kelibsiz nima zakaz qilib olmoqchisiz",
        reply_markup=keyboard_1()
    )


@dp.callback_query(F.data == "tolov")
async def callback_handler(callback: CallbackQuery):
    await callback.answer("Tolanvotdi...")
    await callback.message.answer("Zakazingiz tayor")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    print('Bot is running')
    asyncio.run(main())