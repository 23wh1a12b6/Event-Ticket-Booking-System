from fastapi import FastAPI
from app.routers.bookings import router as bookings_router
from app.database import Base, engine
from app.models import User
from app.routers.auth import router as auth_router
from app.routers.events import router as events_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(
    auth_router,
    prefix="/api/auth",
    tags=["Authentication"]
)
app.include_router(
    events_router,
    prefix="/api/events",
    tags=["Events"]
)
app.include_router(
    bookings_router,
    prefix="/api/bookings",
    tags=["Bookings"]
)