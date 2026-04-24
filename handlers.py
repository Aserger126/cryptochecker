from aiogram.filters import CommandStart, Command
from aiogram import F, Router, types
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.types import Message, PreCheckoutQuery, LabeledPrice
from aiogram.utils.keyboard import InlineKeyboardBuilder
from main import dp

router = Router()

registration_data = {}

@dp.message(Command("start"))
async def cmd_start(message: Message):
    """
    Обработчик команды /start для проверки работы бота
    """
    await message.answer("Бот запущен и будет отправлять цены каждые 5 минут!")
