from aiogram import Router
from aiogram.types import Message

router = Router()


# ---------------------------
# FALLBACK (НЕ ОСНОВНОЙ ФАЙЛ)
# ---------------------------
@router.message()
async def fallback(message: Message):

    # игнорируем всё, что не кнопки и не /polls
    if message.text and message.text.startswith("/polls"):
        return

    await message.answer("ℹ Используй /polls для начала опроса")