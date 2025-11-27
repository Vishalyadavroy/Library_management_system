from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from app.models import RoleEnum, LoanStatus

# --- User ---
class UserCreate(BaseModel):
   
    email: EmailStr
    password: str = Field(min_length=6)
    full_name: Optional[str]
    role: Optional[RoleEnum] = RoleEnum.user

class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str]
    role: RoleEnum
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True

# --- Auth ---
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: Optional[str] = None
    exp: Optional[int] = None
    role: Optional[RoleEnum] = None

class LoginIn(BaseModel):
    email: EmailStr
    password: str

# --- Book ---
class BookCreate(BaseModel):
    title: str
    author: Optional[str]
    isbn: Optional[str]
    total_copies: int = 1

class BookOut(BaseModel):
    id: int
    title: str
    author: Optional[str]
    isbn: Optional[str]
    total_copies: int
    available_copies: int
    created_at: datetime

    class Config:
        orm_mode = True

# --- Loan ---
class LoanCreate(BaseModel):
    book_id: int
    user_id: Optional[int] = None   # admin/teacher can pass; otherwise taken from token
    due_date: Optional[datetime]

class LoanOut(BaseModel):
    id: int
    user_id: int
    book_id: int
    borrowed_at: datetime
    due_date: Optional[datetime]
    returned_at: Optional[datetime]
    status: LoanStatus

    class Config:
        orm_mode = True
