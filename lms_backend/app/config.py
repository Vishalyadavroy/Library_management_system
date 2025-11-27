from pydantic_settings import BaseSettings
from typing import List  # <-- IMPORTANT

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./lms.db"
    SECRET_KEY: str = "supersecretkey"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # FIXED: Use List[str] instead of list[str]
    CORS_ORIGINS: List[str] = [
        "http://127.0.0.1:8000",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
    ]

    class Config:
        env_file = ".env"

settings = Settings()
