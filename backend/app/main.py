from fastapi import FastAPI

from app.database import Base, engine
from app.models import User
from app.routers.auth import router as auth_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(
    auth_router,
    prefix="/api/auth",
    tags=["Authentication"]
)