#импортируемые библиотеки
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import asyncio
import logging
import requests
from config import API_TOKEN
from writeprice import send_price_updates
#импортируемые файлы
#from config import API_TOKEN
#from handlers import router

#объекты
bot = Bot(token=API_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()
flag_pash = False


# ОЖИДАНИЕ
async def main():
    #dp.include_router(router)
    asyncio.create_task(send_price_updates(bot))
    await dp.start_polling(bot)


# Запуск бота
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("BOT OFF")