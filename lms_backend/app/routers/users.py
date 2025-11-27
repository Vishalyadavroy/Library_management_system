from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.deps import get_db, active_user
from app.auth import require_role
from app.models import RoleEnum

router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("/me", response_model=schemas.UserOut)
def read_own_profile(current = Depends(active_user)):
    return current

@router.get("/", response_model=List[schemas.UserOut])
def list_all_users(skip:int=0, limit:int=50, db: Session = Depends(get_db), _=Depends(require_role(RoleEnum.admin))):
    return crud.list_users(db, skip=skip, limit=limit)
