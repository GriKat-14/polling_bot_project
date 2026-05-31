from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def polls_keyboard(polls: list):
    keyboard = []

    for poll in polls:
        keyboard.append([
            InlineKeyboardButton(
                text=poll["title"],
                callback_data=f"poll:{poll['id']}"
            )
        ])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)