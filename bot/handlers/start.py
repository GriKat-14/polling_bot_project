from aiogram import Router, F
from aiogram.types import Message

from bot.api import create_user

router = Router()


@router.message(F.text == "/start")
async def start(message: Message):

    user = message.from_user
    if user is None:
        return

    created_user = create_user(
        telegram_id=user.id,
        username=user.username or ""
    )

    await message.answer(
        "Бот опросов запущен.\n\n/polls — список опросов"
    )