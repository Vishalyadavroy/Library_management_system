from sqlalchemy.orm import Session
from app import models, schemas, utils
from typing import List, Optional
from datetime import datetime


# ----user------
def create_user(db:Session, user_in:schemas.UserCreate):
    hashed = utils.get_password_hash(user_in.password)
    db_user = models.User(email=user_in.email, full_name = user_in.full_name, hashed_password=hashed, role=user_in.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db:Session, email:str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_id(db:Session, user_id:int):
    return db.query(models.User).filter(models.User.id==user_id).first()

def list_users(db:Session, skip:int = 0, limit:int=100):
    return db. query(models.User).offset(skip).limit(limit).all()

# ---Book----
def create_book(db:Session, book_in:schemas.BookCreate):
    book = models.Book(
        title=book_in.title,
        author=book_in.author,
        isbn=book_in.isbn,
        total_copies=book_in.total_copies,
        available_copies = book_in.total_copies
    )
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def get_book(db:Session , book_id:int):
    return db.query(models.Book).filter(models.Book.id==book_id).first()

def list_book(db:Session , skip:int=0, limit:int=50, q:Optional[str]=None):
    query = db.query(models.Book)
    if q:
        q_like= f"%{q}%"
        query = query.filter(models.Book.title.ilike(q_like))|(models.Book.isbn.ilike(q_like))
    return query.offset(skip).limit(limit).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def update_book_copies(db: Session, book: models.Book, delta: int):
    book.available_copies = max(0, book.available_copies + delta)
    book.total_copies = max(book.total_copies, book.available_copies)
    db.commit()
    db.refresh(book)
    return book

#--loans----

def borrow_book(db: Session, user: models.User, book: models.Book, due_date: Optional[datetime]=None):
    if book.available_copies <= 0:
        raise ValueError("No copies available")
    loan = models.Loan(user_id=user.id, book_id=book.id, due_date=due_date)
    book.available_copies -= 1
    db.add(loan)
    db.add(book)
    db.commit()
    db.refresh(loan)
    return loan

def return_book(db: Session, loan: models.Loan):
    if loan.status != models.LoanStatus.borrowed:
        raise ValueError("Loan is not in borrowed state")
    loan.status = models.LoanStatus.returned
    loan.returned_at = datetime.utcnow()
    book = loan.book
    book.available_copies += 1
    db.add(loan)
    db.add(book)
    db.commit()
    db.refresh(loan)
    return loan

def get_loans_for_user(db: Session, user_id: int):
    return db.query(models.Loan).filter(models.Loan.user_id == user_id).all()

def get_loan(db: Session, loan_id: int):
    return db.query(models.Loan).filter(models.Loan.id == loan_id).first()



def list_books(db: Session, skip: int = 0, limit: int = 10, q: str = None):
    query = db.query(models.Book)

    if q:
        query = query.filter(
            models.Book.title.ilike(f"%{q}%") |
            models.Book.author.ilike(f"%{q}%")
        )

    return query.offset(skip).limit(limit).all()
