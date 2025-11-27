from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.deps import get_db
from app.auth import require_role
from app.models import RoleEnum
from app import crud

router = APIRouter(prefix="/api/admin", tags=["admin"], dependencies=[Depends(require_role(RoleEnum.admin))])

@router.get("/stats")
def stats(db: Session = Depends(get_db)):
    users_count = db.query(crud.models.User).count()
    books_count = db.query(crud.models.Book).count()
    loans_count = db.query(crud.models.Loan).count()
    # More aggregated stats can be added
    return {"users": users_count, "books": books_count, "loans": loans_count}
