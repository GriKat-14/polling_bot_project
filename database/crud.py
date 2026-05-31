from sqlalchemy.orm import Session
from sqlalchemy import func

from database.models.poll import Poll
from database.models.question import Question
from database.models.option import Option
from database.models.response import Response
from database.models.user import User

def get_or_create_user(db: Session, telegram_id: int, username: str = ''):
    user = db.query(User).filter(User.telegram_id == telegram_id).first()

    if user:
        return user

    user = User(telegram_id=telegram_id, username=username)
    db.add(user)
    db.commit()
    db.refresh(user)

    return user

def create_poll(db: Session, title: str, description: str = ''):
    poll = Poll(title=title, description=description)

    db.add(poll)
    db.commit()
    db.refresh(poll)

    return poll


def get_polls(db: Session):
    return db.query(Poll).all()


def delete_poll(db: Session, poll_id: int):

    questions = db.query(Question).filter(
        Question.poll_id == poll_id
    ).all()

    for question in questions:

        options = db.query(Option).filter(
            Option.question_id == question.id
        ).all()

        for option in options:

            db.query(Response).filter(
                Response.option_id == option.id
            ).delete()

        db.query(Option).filter(
            Option.question_id == question.id
        ).delete()

    db.query(Question).filter(
        Question.poll_id == poll_id
    ).delete()

    poll = db.query(Poll).filter(
        Poll.id == poll_id
    ).first()

    if poll:
        db.delete(poll)

    db.commit()

    return poll

def add_question(db: Session, poll_id: int, question_text: str):
    question = Question(
        poll_id=poll_id,
        question_text=question_text
    )

    db.add(question)
    db.commit()
    db.refresh(question)

    return question

def delete_question(db: Session, question_id: int):

    options = db.query(Option).filter(
        Option.question_id == question_id
    ).all()

    for option in options:

        db.query(Response).filter(
            Response.option_id == option.id
        ).delete()

    db.query(Option).filter(
        Option.question_id == question_id
    ).delete()

    db.query(Question).filter(
        Question.id == question_id
    ).delete()

    db.commit()


def get_questions(db: Session, poll_id: int):
    return db.query(Question).filter(Question.poll_id == poll_id).all()

def add_option(db: Session, question_id: int, option_text: str):
    option = Option(
        question_id=question_id,
        option_text=option_text
    )

    db.add(option)
    db.commit()
    db.refresh(option)

    return option


def get_options(db: Session, question_id: int):
    return db.query(Option).filter(Option.question_id == question_id).all()

def save_response(db: Session, user_id: int, question_id: int, option_id: int):
    response = Response(
        user_id=user_id,
        question_id=question_id,
        option_id=option_id
    )

    db.add(response)
    db.commit()
    db.refresh(response)

    return response



def delete_option(db: Session, option_id: int):

    db.query(Response).filter(
        Response.option_id == option_id
    ).delete()

    db.query(Option).filter(
        Option.id == option_id
    ).delete()

    db.commit()


def get_poll_results(db: Session, poll_id: int):
    results = db.query(
        Option.option_text,
        func.count(Response.id).label("vote_count")
    ).join(Response, Response.option_id == Option.id)\
     .join(Question, Question.id == Option.question_id)\
     .filter(Question.poll_id == poll_id)\
     .group_by(Option.id)\
     .all()
    
    # Преобразуем кортежи в словари
    return [
        {
            "option_text": option_text,
            "vote_count": vote_count
        }
        for option_text, vote_count in results
    ]

def get_all_questions(db: Session, poll_id: int):
    return db.query(Question).filter(
        Question.poll_id == poll_id
    ).all()

def get_user_history(db: Session, user_id: int):
    return (
        db.query(
            Poll.title,
            Question.question_text,
            Option.option_text
        )
        .join(Question, Question.poll_id == Poll.id)
        .join(Response, Response.question_id == Question.id)
        .join(Option, Option.id == Response.option_id)
        .filter(Response.user_id == user_id)
        .all()
    )