from datetime import datetime
from enum import Enum

from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from database import Base
from sqlalchemy import Enum as SAEnum


class DBBook(Base):
    __tablename__ = "books"

    id : int = Column(Integer, primary_key=True)
    isbn : str = Column(String)
    title: str = Column(String)
    author: str = Column(String)
    publisher: str = Column(String, nullable=True)
    publishedYear: int = Column(Integer, nullable=True)
    isAvailable: bool = Column(Boolean, nullable=False)

class LoanStatus(str, Enum):
    active = "ACTIVE"
    passive = "PASSIVE"

class DBLoan(Base):
    __tablename__ = "loan"

    id: int = Column(Integer, primary_key=True)
    bookId = Column(Integer, ForeignKey("books.id"), nullable=False)
    userId: int = Column(Integer)
    borrowedAt: datetime = Column(DateTime)
    dueDate: datetime = Column(DateTime)
    returnedAt : datetime = Column(DateTime)
    status : LoanStatus = Column(SAEnum(LoanStatus))
