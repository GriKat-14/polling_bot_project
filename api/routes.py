from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
import database.crud as crud

from typing import Optional

router = APIRouter()

@router.post("/users")
def create_user(telegram_id: int, username: str = "", db: Session = Depends(get_db)):
    return crud.get_or_create_user(db, telegram_id, username)

@router.post("/polls")
def create_poll(title: str, description: str = "", db: Session = Depends(get_db)):
    return crud.create_poll(db, title, description)

@router.get("/polls")
def get_polls(db: Session = Depends(get_db)):
    return crud.get_polls(db)

@router.post("/questions")
def add_question(poll_id: int, question_text: str, db: Session = Depends(get_db)):
    return crud.add_question(db, poll_id, question_text)

@router.get("/questions")
def get_questions(poll_id: int, db: Session = Depends(get_db)):
    questions = crud.get_questions(db, poll_id)

    return [
        {
            "id": q.id,
            "question_text": q.question_text
        }
        for q in questions
    ]

@router.post("/options")
def add_option(question_id: int, option_text: str, db: Session = Depends(get_db)):
    return crud.add_option(db, question_id, option_text)

@router.get("/options")
def get_options(question_id: int, db: Session = Depends(get_db)):
    options = crud.get_options(db, question_id)
    return [
        {
            "id": opt.id,
            "option_text": opt.option_text
        }
        for opt in options
    ]

@router.post("/response")
def save_response(user_id: int, question_id: int, option_id: int, db: Session = Depends(get_db)):
    return crud.save_response(db, user_id, question_id, option_id)

@router.get("/results/{poll_id}")
def get_results(poll_id: int, db: Session = Depends(get_db)):
    return crud.get_poll_results(db, poll_id)