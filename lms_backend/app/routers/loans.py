from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.deps import get_db, active_user
from app.auth import require_role
from app.models import RoleEnum

router = APIRouter(prefix="/api/loans", tags=["loans"])

@router.post("/borrow", response_model=schemas.LoanOut)
def borrow(loan_in: schemas.LoanCreate, db: Session = Depends(get_db), current = Depends(active_user)):
    # If not admin, user can only borrow for self
    if current.role != RoleEnum.admin and loan_in.user_id and loan_in.user_id != current.id:
        raise HTTPException(403, "Cannot borrow on behalf of others")
    user = current
    if loan_in.user_id and current.role == RoleEnum.admin:
        user = crud.get_user_by_id(db, loan_in.user_id)
        if not user:
            raise HTTPException(404, "User not found")
    book = crud.get_book(db, loan_in.book_id)
    if not book:
        raise HTTPException(404, "Book not found")
    try:
        loan = crud.borrow_book(db, user, book, loan_in.due_date)
    except ValueError as e:
        raise HTTPException(400, str(e))
    return loan

@router.post("/return/{loan_id}", response_model=schemas.LoanOut)
def return_book(loan_id: int, db: Session = Depends(get_db), current = Depends(active_user)):
    loan = crud.get_loan(db, loan_id)
    if not loan:
        raise HTTPException(404, "Loan not found")
    if loan.user_id != current.id and current.role != RoleEnum.admin:
        raise HTTPException(403, "Not allowed to return this loan")
    try:
        returned = crud.return_book(db, loan)
    except ValueError as e:
        raise HTTPException(400, str(e))
    return returned

@router.get("/me", response_model=List[schemas.LoanOut])
def my_loans(db: Session = Depends(get_db), current = Depends(active_user)):
    return crud.get_loans_for_user(db, current.id)
