from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Event

from datetime import datetime
router = APIRouter()


@router.get("")
def get_events(db: Session = Depends(get_db)):
    events = db.query(Event).filter(
    Event.event_datetime >= datetime.now()
    ).all()
    return events