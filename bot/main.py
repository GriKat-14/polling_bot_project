import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from bot.config import BOT_TOKEN

from bot.handlers.start import router as start_router
from bot.handlers.polls import router as polls_router
from bot.handlers.answers import router as answers_router


# вљ пёЏ Р·Р°С‰РёС‚Р° РѕС‚ РїСѓСЃС‚РѕРіРѕ С‚РѕРєРµРЅР°
if not BOT_TOKEN:
    raise ValueError("вќЊ BOT_TOKEN not found in .env file")

# СЃРѕР·РґР°С‘Рј Р±РѕС‚Р° Рё РґРёСЃРїРµС‚С‡РµСЂ
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# РїРѕРґРєР»СЋС‡Р°РµРј РѕР±СЂР°Р±РѕС‚С‡РёРєРё
dp.include_router(start_router)
dp.include_router(polls_router)
dp.include_router(answers_router)


async def main():
    print("Bot is running...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())