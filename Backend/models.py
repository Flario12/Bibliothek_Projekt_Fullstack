from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel

from datetime import datetime
from enum import Enum

class Book(BaseModel):
    id: int
    isbn: str
    title: str
    author: str
    publisher: str | None = None
    publisherYear: int | None = None
    isAvailable: bool

class Loan(BaseModel):
    id: int
    bookId: int
    UserId: int
    borrowAt: datetime
    dueDate: datetime
    returned_at : datetime
    # Fehlt noch status: Es fehlt auch noch eine Enum Class
