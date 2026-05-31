from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database.base import Base
from database import crud

engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base.metadata.create_all(bind=engine)


def get_test_db():
    return TestingSessionLocal()


def test_create_user() -> None:

    db = get_test_db()

    user = crud.get_or_create_user(
        db,
        telegram_id=123456789,
        username="test_user"
    )

    assert user.id is not None
    assert user.telegram_id == 123456789


def test_create_poll() -> None:

    db = get_test_db()

    poll = crud.create_poll(
        db,
        title="Тестовый опрос",
        description="Описание"
    )

    assert poll.id is not None
    assert poll.title == "Тестовый опрос"


def test_add_question() -> None:

    db = get_test_db()

    poll = crud.create_poll(
        db,
        title="Опрос"
    )

    question = crud.add_question(
        db,
        poll.id,
        "Ваш возраст?"
    )

    assert question.id is not None
    assert question.poll_id == poll.id


def test_add_option() -> None:

    db = get_test_db()

    poll = crud.create_poll(db, "Опрос")

    question = crud.add_question(
        db,
        poll.id,
        "Ваш возраст?"
    )

    option = crud.add_option(
        db,
        question.id,
        "18-25"
    )

    assert option.id is not None
    assert option.question_id == question.id


def test_save_response() -> None:

    db = get_test_db()

    user = crud.get_or_create_user(
        db,
        telegram_id=999999
    )

    poll = crud.create_poll(
        db,
        "Тест"
    )

    question = crud.add_question(
        db,
        poll.id,
        "Вопрос"
    )

    option = crud.add_option(
        db,
        question.id,
        "Ответ"
    )

    response = crud.save_response(
        db,
        user.id,
        question.id,
        option.id
    )

    assert response.id is not None
    assert response.user_id == user.id