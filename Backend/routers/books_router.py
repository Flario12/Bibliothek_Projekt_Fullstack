from datetime import datetime

from fastapi import APIRouter, Depends
from fastapi_restful.cbv import cbv
from pydantic import BaseModel, StringConstraints, Field
from sqlalchemy.orm import Session
from database import get_db
import models
from routers.base import BaseAPI


# KI: Claude
from typing import Annotated


router = APIRouter(prefix="/books", tags=["Books"])


# KI: Claude, Prompt: Wie kann ich ein Regex für das validieren der isbn erstellen?
ISBNString = (
    Annotated)[str,
    StringConstraints(
        pattern=r"^97[89]-[0-9]{1,7}-[0-9]{1,7}-[0-9]{1,7}-[0-9]$",
        min_length=13,
        max_length=17),
    Field(
        description = "Die isbn müss mindestens 5 Bindestriche enthalten und eine"
                      "Länge von mindestens 13 Zeichen bis maximal 17 Zeichen haben"

    )
]


class BookCreate(BaseModel):
    isbn : ISBNString
    title : str
    author : str
    publisher : str
    publishedYear : datetime
    isAvailable : bool
    tags: list = []


class BookResponse(BookCreate):
    id : int
    model_config = {"from_attributes" : True}



@cbv(router)
class BookAPI(BaseAPI):

    db: Session = Depends(get_db)

    @router.get("/book", response_model=list[BookResponse])
    def get_all_books(self):
        return self.db.query(models.DBBook).all()


    @router.get("/{book_id}", response_model=BookResponse, status_code=200)
    def get_book(self, book_id : int):
        db_book = self.get_or_404(self.db, models.DBBook, book_id)

        return db_book


    @router.post("/book", response_model=BookResponse, status_code=201)
    def add_book(self, book: BookCreate):
        db_book = models.DBBook(isbn=book.isbn, title=book.title, author=book.author,
                                publisher=book.publisher, publishedYear=book.publishedYear,
                                isAvailable=book.isAvailable)

        self.db.add(db_book)
        self.db.commit()
        self.db.refresh(db_book)
        return db_book


    @router.delete("/{book_id}", status_code=204)
    def delete_book(self, book_id : int):
        db_book = self.get_or_404(self.db, models.DBBook, book_id)
        self.db.delete(db_book)
        self.db.commit()



