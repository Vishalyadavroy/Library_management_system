from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from app.config import settings
from app.database import SessionLocal
from app import crud
from app.schemas import TokenPayload
from app.models import RoleEnum

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/token")  # path for token

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = crud.get_user_by_id(db, int(user_id))
    if not user:
        raise credentials_exception
    return user

def require_role(role: RoleEnum):
    def role_checker(user = Depends(get_current_user)):
        if user.role != role and user.role != RoleEnum.admin:
            # admin can always perform others ops
            raise HTTPException(status_code=403, detail="Operation not permitted")
        return user
    return role_checker
