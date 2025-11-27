from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import init_db
from app.routers import auth as auth_router, users as users_router, books as books_router, loans as loans_router, admin as admin_router

def create_app():
    app = FastAPI(title="LMS Backend", version="0.1.0")

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # include routers
    app.include_router(auth_router.router)
    app.include_router(users_router.router)
    app.include_router(books_router.router)
    app.include_router(loans_router.router)
    app.include_router(admin_router.router)

    @app.on_event("startup")
    def on_startup():
        init_db()  # create tables if not present

    return app

app = create_app()
