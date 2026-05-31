import requests
from bot.config import API_URL


# ---------------------------
# СОЗДАТЬ ПОЛЬЗОВАТЕЛЯ
# ---------------------------
def create_user(telegram_id: int, username: str = ""):
    return requests.post(
        f"{API_URL}/users",
        params={
            "telegram_id": telegram_id,
            "username": username
        }
    ).json()

# ---------------------------
# ПОЛУЧИТЬ ОПРОСЫ
# ---------------------------
def get_polls():
    return requests.get(f"{API_URL}/polls").json()


# ---------------------------
# ПОЛУЧИТЬ ВОПРОСЫ
# ---------------------------
def get_questions(poll_id: int):
    return requests.get(
        f"{API_URL}/questions",
        params={"poll_id": poll_id}
    ).json()


# ---------------------------
# ПОЛУЧИТЬ ВАРИАНТЫ ОТВЕТОВ
# ---------------------------
def get_options(question_id: int):
    return requests.get(
        f"{API_URL}/options",
        params={"question_id": question_id}
    ).json()


# ---------------------------
# ОТПРАВИТЬ ОТВЕТ
# ---------------------------
def send_response(user_id: int, question_id: int, option_id: int):
    return requests.post(
        f"{API_URL}/response",
        params={
            "user_id": user_id,
            "question_id": question_id,
            "option_id": option_id
        }
    ).json()

def get_results(poll_id: int):
    return requests.get(
        f"{API_URL}/results/{poll_id}"
    ).json()