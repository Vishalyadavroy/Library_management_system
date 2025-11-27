from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schemas, crud, utils
from app.auth import get_db, oauth2_scheme
from datetime import timedelta
from app.config import settings
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(prefix="/api/auth" , tags=["auth"])

@router.post("/register", response_model=schemas.UserOut)
def register(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_email(db, user_in.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user = crud.create_user(db=db, user_in=user_in)
    return user




@router.post("/token", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, form_data.username)
    if not user or not utils.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    access_token = utils.create_access_token(subject=str(user.id), role=user.role.value)
    return {"access_token": access_token, "token_type": "bearer"}


# from fastapi.security import OAuth2PasswordRequestForm
# from fastapi import Depends, APIRouter, HTTPException

# @router.post("/token", response_model=schemas.Token)
# def login(
#     form_data: OAuth2PasswordRequestForm = Depends(),
#     db: Session = Depends(get_db)
# ):
#     user = crud.get_user_by_email(db, form_data.username)

#     if not user or not utils.verify_password(form_data.password, user.hashed_password):
#         raise HTTPException(status_code=401, detail="Invalid email or password")

#     access_token = utils.create_access_token(
#         subject=str(user.id),
#         role=user.role.value
#     )

    # return {"access_token": access_token, "token_type": "bearer"}
