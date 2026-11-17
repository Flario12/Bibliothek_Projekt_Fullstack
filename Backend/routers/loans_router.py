from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from fastapi_restful.cbv import cbv
from pydantic import BaseModel
from sqlalchemy.orm import Session
# Eigene Module importieren
from database import get_db
import models
from models import LoanStatus
from routers.base import BaseAPI

from typing import Optional
from enum import Enum


router = APIRouter(prefix="/loans", tags=["Loans"])


class LoanCreate(BaseModel):
    bookId: int
    userId: int
    borrowedAt: datetime
    dueDate: datetime
    returnedAt: Optional[datetime] = None
    status: LoanStatus = LoanStatus.active


class LoanResponse(LoanCreate):
    id: int
    model_config = {"from_attributes": True}


@cbv(router)
class LoanAPI(BaseAPI):
    db : Session = Depends(get_db)

    @router.get("/loan", response_model=list[LoanResponse], status_code=200)
    def get_loans(self):
        return self.db.query(models.DBLoan).all()

    @router.post("/loan", response_model=LoanResponse, status_code=201)
    def add_loan(self, loan: LoanCreate):
        book = self.db.get(models.DBBook, loan.bookId)
        if book is None:
            raise HTTPException(status_code=404, detail=f"Buch mit ID {loan.bookId} existiert nicht")

        db_loan = models.DBLoan(bookId=loan.bookId, userId=loan.userId, borrowedAt=loan.borrowedAt,
                                dueDate=loan.dueDate, returnedAt=loan.returnedAt, status=loan.status)

        self.db.add(db_loan)
        self.db.commit()
        self.db.refresh(db_loan)
        return db_loan


    @router.patch("/loan/{loan_id}", response_model=LoanResponse, status_code=200)
    def change_loan(self, loan_id : int, loan : LoanResponse):
        db_loan = self.get_or_404(self.db, models.DBLoan, loan_id)

        if db_loan is None:
            raise HTTPException(status_code=404, detail=f"Buchung mit der ID {loan_id} konnte nicht gefunden werden")


        # Claude-prompt: Ändere beim Loan nur die Werte, die im Request mitgeschickt wurden.
        aenderungen = loan.model_dump(exclude_unset=True)


        for feld, wert in aenderungen.items():
            setattr(db_loan, feld, wert)

        self.db.commit()
        self.db.refresh(db_loan)
        return db_loan