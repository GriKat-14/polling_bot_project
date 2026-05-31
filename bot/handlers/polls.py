from aiogram import Router, F
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    FSInputFile,
    InaccessibleMessage
)

from bot.utils.chart import create_chart
from bot.api import (
    get_polls,
    get_questions,
    get_options,
    send_response,
    get_results
)

router = Router()


def extract_message(msg):
    if msg is None:
        return None

    if isinstance(msg, InaccessibleMessage):
        return None

    return msg


# ---------------------------
# Клавиатура со списком опросов
# ---------------------------
def build_polls_keyboard(polls):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=p["title"],
                    callback_data=f"poll:{p['id']}"
                )
            ]
            for p in polls
        ]
    )


# ---------------------------
# Команда /polls
# ---------------------------
@router.message(F.text == "/polls")
async def polls(message: Message):

    polls = get_polls()

    if not polls:
        await message.answer("❌ Опросов нет")
        return

    await message.answer(
        "📊 Выберите опрос:",
        reply_markup=build_polls_keyboard(polls)
    )


# ---------------------------
# Выбор опроса
# ---------------------------
@router.callback_query(F.data.startswith("poll:"))
async def select_poll(callback: CallbackQuery):

    data = callback.data

    if not data:
        await callback.answer("Ошибка данных")
        return

    _, poll_id = data.split(":")

    questions = get_questions(int(poll_id))

    if not questions:
        msg = extract_message(callback.message)

        if msg:
            await msg.answer("❌ В этом опросе нет вопросов")

        await callback.answer()
        return

    msg = extract_message(callback.message)

    if msg is None:
        await callback.answer("Сообщение недоступно")
        return

    await send_question(
        msg,
        int(poll_id),
        0,
        questions
    )

    await callback.answer()


# ---------------------------
# Отправка вопроса
# ---------------------------
async def send_question(
    message: Message,
    poll_id: int,
    index: int,
    questions
):

    if index >= len(questions):

        await message.answer(
            "✅ Опрос завершён",
            reply_markup=main_menu_keyboard()
        )

        return

    question = questions[index]

    question_id = question["id"]
    question_text = question["question_text"]

    options = get_options(question_id)

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=option["option_text"],
                    callback_data=(
                        f"ans:{question_id}:"
                        f"{option['id']}:"
                        f"{poll_id}:"
                        f"{index}"
                    )
                )
            ]
            for option in options
        ]
    )

    await message.answer(
        f"❓ Вопрос {index + 1}/{len(questions)}\n\n"
        f"{question_text}",
        reply_markup=keyboard
    )


# ---------------------------
# Обработка ответа
# ---------------------------
@router.callback_query(F.data.startswith("ans:"))
async def answer(callback: CallbackQuery):

    data = callback.data

    if not data:
        await callback.answer("Ошибка данных")
        return

    parts = data.split(":")

    if len(parts) != 5:
        await callback.answer("Ошибка формата")
        return

    _, question_id, option_id, poll_id, index = parts

    send_response(
        user_id=callback.from_user.id,
        question_id=int(question_id),
        option_id=int(option_id)
    )

    await callback.answer("Ответ сохранён")

    questions = get_questions(int(poll_id))

    msg = extract_message(callback.message)

    if msg is None:
        return

    await send_question(
        msg,
        int(poll_id),
        int(index) + 1,
        questions
    )


# ---------------------------
# Главное меню после опроса
# ---------------------------
def main_menu_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📊 Выбрать опрос",
                    callback_data="menu:polls"
                ),
                InlineKeyboardButton(
                    text="📈 Результаты",
                    callback_data="menu:results"
                )
            ]
        ]
    )


# ---------------------------
# Кнопка "Выбрать опрос"
# ---------------------------
@router.callback_query(F.data == "menu:polls")
async def open_polls_menu(callback: CallbackQuery):

    polls = get_polls()

    msg = extract_message(callback.message)

    if msg is None:
        return

    if not polls:
        await msg.answer("❌ Опросов нет")
        return

    await msg.answer(
        "📊 Выберите опрос:",
        reply_markup=build_polls_keyboard(polls)
    )

    await callback.answer()


# ---------------------------
# Кнопка "Результаты"
# ---------------------------
@router.callback_query(F.data == "menu:results")
async def show_results(callback: CallbackQuery):

    # Пока показываем результаты первого опроса
    poll_id = 1

    results = get_results(poll_id)

    msg = extract_message(callback.message)

    if msg is None:
        return

    if not results:
        await msg.answer("Нет данных для отображения")
        await callback.answer()
        return

    text = "📊 Результаты опроса\n\n"

    for item in results:
        text += (
            f"{item['option_text']} — "
            f"{item['vote_count']} голосов\n"
        )

    await msg.answer(text)

    file_path = create_chart(results)

    photo = FSInputFile(file_path)

    await msg.answer_photo(photo)

    await callback.answer()