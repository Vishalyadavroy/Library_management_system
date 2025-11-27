from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app import crud, schemas
from app.deps import get_db, active_user
from app.models import RoleEnum
from app.auth import require_role

router = APIRouter(prefix="/api/books", tags=["books"])

@router.post("/", response_model=schemas.BookOut, dependencies=[Depends(require_role(RoleEnum.admin))])
def create_book(book_in: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book_in)

@router.get("/", response_model=List[schemas.BookOut])
def list_books(skip:int=0, limit:int=50, q:Optional[str]=None, db: Session = Depends(get_db)):
    return crud.list_books(db, skip=skip, limit=limit, q=q)

@router.get("/{book_id}", response_model=schemas.BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(404, "Book not found")
    return book


@router.put("/{book_id}/copies")
def change_book_copies(book_id: int, delta: int, db: Session = Depends(get_db)):
    book = crud.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return crud.update_book_copies(db, book, delta)
