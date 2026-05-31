from fastapi.responses import StreamingResponse
import io
import csv

from fastapi import APIRouter, Request, Form, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from database.db import get_db
from database import crud
from database.models.user import User
from database.models.poll import Poll
from database.models.response import Response
from database.models.question import Question
from database.models.option import Option

import matplotlib.pyplot as plt
from fastapi.responses import FileResponse

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/")
def dashboard(request: Request, db: Session = Depends(get_db)):
    users_count = db.query(User).count()
    polls_count = db.query(Poll).count()
    responses_count = db.query(Response).count()

    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={
        "users_count": users_count,
        "polls_count": polls_count,
        "responses_count": responses_count
    }
)

@router.get("/users")
def users_page(request: Request, db: Session = Depends(get_db)):
    users = db.query(User).all()

    return templates.TemplateResponse(
    request=request,
    name="users.html",
    context={
        "users": users
    }
)


@router.get("/polls/dashboard")
def polls_page(request: Request, db: Session = Depends(get_db)):

    polls = db.query(Poll).all()

    polls_data = []

    for poll in polls:

        questions = db.query(Question).filter(
            Question.poll_id == poll.id
        ).all()

        questions_data = []

        for question in questions:

            options = db.query(Option).filter(
                Option.question_id == question.id
            ).all()

            questions_data.append(
                {
                    "question": question,
                    "options": options
                }
            )

        polls_data.append(
            {
                "poll": poll,
                "questions": questions_data
            }
        )

    return templates.TemplateResponse(
        request=request,
        name="polls.html",
        context={
            "polls_data": polls_data
        }
    )

@router.post("/polls/create")
def create_poll_dashboard(
    title: str = Form(...),
    description: str = Form(""),
    db: Session = Depends(get_db)
):

    crud.create_poll(
        db,
        title,
        description
    )

    return RedirectResponse(
        url="/polls/dashboard",
        status_code=303
    )

@router.post("/polls/delete/{poll_id}")
def delete_poll_dashboard(
    poll_id: int,
    db: Session = Depends(get_db)
):

    crud.delete_poll(db, poll_id)

    return RedirectResponse(
        "/polls/dashboard",
        status_code=303
    )

@router.post("/questions/create")
def create_question_dashboard(
    poll_id: int = Form(...),
    question_text: str = Form(...),
    db: Session = Depends(get_db)
):

    crud.add_question(
        db,
        poll_id,
        question_text
    )

    return RedirectResponse(
        "/polls/dashboard",
        status_code=303
    )

@router.post("/questions/delete/{question_id}")
def delete_question_dashboard(
    question_id: int,
    db: Session = Depends(get_db)
):

    crud.delete_question(
        db,
        question_id
    )

    return RedirectResponse(
        "/polls/dashboard",
        status_code=303
    )

@router.post("/options/create")
def create_option_dashboard(
    question_id: int = Form(...),
    option_text: str = Form(...),
    db: Session = Depends(get_db)
):

    crud.add_option(
        db,
        question_id,
        option_text
    )

    return RedirectResponse(
        "/polls/dashboard",
        status_code=303
    )

@router.post("/options/delete/{option_id}")
def delete_option_dashboard(
    option_id: int,
    db: Session = Depends(get_db)
):

    crud.delete_option(
        db,
        option_id
    )

    return RedirectResponse(
        "/polls/dashboard",
        status_code=303
    )

@router.get("/users/{user_id}")
def user_history(request: Request, user_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    history = crud.get_user_history(db, user_id)

    return templates.TemplateResponse(
        request=request,
        name="user_history.html",
        context={
            "user": user,
            "history": history
        }
    )

@router.get("/polls/{poll_id}/chart")
def poll_chart(poll_id: int, db: Session = Depends(get_db)):

    results = crud.get_poll_results(db, poll_id)

    if not results:
        return {"error": "Нет данных"}

    labels = [r["option_text"] for r in results]
    values = [r["vote_count"] for r in results]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, values)
    plt.title("Результаты опроса")
    plt.ylabel("Количество голосов")

    path = f"chart_{poll_id}.png"

    plt.savefig(path)
    plt.close()

    return FileResponse(path)


@router.get("/polls/{poll_id}/csv")
def export_poll_csv(
    poll_id: int,
    db: Session = Depends(get_db)
):

    results = crud.get_poll_results(db, poll_id)

    output = io.StringIO()

    writer = csv.writer(output, delimiter=";")

    writer.writerow([
        "Вариант ответа",
        "Количество голосов"
    ])

    for row in results:
        writer.writerow([
            row["option_text"],
            row["vote_count"]
        ])

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
            f"attachment; filename=poll_{poll_id}_results.csv"
        }
    )