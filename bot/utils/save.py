from aiogram.types import Message, CallbackQuery, InaccessibleMessage


def safe_text(message: Message) -> str:
    return message.text or ""


def safe_data(callback: CallbackQuery) -> str:
    return callback.data or ""


def safe_message(callback: CallbackQuery) -> Message | None:
    msg = callback.message

    if msg is None:
        return None

    if isinstance(msg, InaccessibleMessage):
        return None
    
    return msg