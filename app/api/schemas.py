from datetime import date
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, Field, StringConstraints

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=100)]


class ChatIn(BaseModel):
    question: Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=500)]


class ChatOut(BaseModel):
    answer: str


class PlanIn(BaseModel):
    subject: Text
    exam_date: date
    topics: list[Text] = Field(min_length=1, max_length=30)


class Day(BaseModel):
    date: str
    topics: list[str]


class PlanOut(BaseModel):
    plan_id: UUID
    subject: str
    exam_date: str
    schedule: list[Day]
