from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.auth import get_current_user
from app import crud
from app.models import RoleEnum

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def active_user(user = Depends(get_current_user)):
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user
