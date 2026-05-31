from database.db import engine
from database.base import Base

# импорт всех моделей, чтобы они зарегистрировались
from database.models.user import User
from database.models.poll import Poll
from database.models.question import Question
from database.models.option import Option
from database.models.response import Response


def init_db():
    Base.metadata.create_all(bind=engine)