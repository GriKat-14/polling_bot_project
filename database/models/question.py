from sqlalchemy import Column, Integer, Text, ForeignKey
from database.base import Base


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    poll_id = Column(Integer, ForeignKey("polls.id"), nullable=False)
    question_text = Column(Text, nullable=False)