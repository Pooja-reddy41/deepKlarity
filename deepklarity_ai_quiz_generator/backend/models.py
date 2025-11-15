from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from database import Base
from pydantic import BaseModel, Field
from typing import List, Optional

class QuizDB(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, nullable=False)
    title = Column(String, nullable=True)
    date_generated = Column(DateTime(timezone=True), server_default=func.now())
    scraped_content = Column(Text, nullable=True)
    full_quiz_data = Column(Text, nullable=False)

class Question(BaseModel):
    question: str
    options: List[str] = Field(..., min_items=4, max_items=4)
    answer: str
    difficulty: str
    explanation: str

class KeyEntities(BaseModel):
    people: List[str] = []
    organizations: List[str] = []
    locations: List[str] = []

class QuizOutput(BaseModel):
    url: Optional[str]
    title: Optional[str]
    summary: str
    key_entities: KeyEntities
    sections: List[str]
    quiz: List[Question]
    related_topics: List[str] = []
