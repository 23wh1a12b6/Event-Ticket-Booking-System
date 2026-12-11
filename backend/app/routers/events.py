
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Event
from app.dependencies import require_admin
from app.schemas.event import EventCreate


router = APIRouter()


@router.get("")
def get_events(db: Session = Depends(get_db)):
    events = db.query(Event).filter(
        Event.event_datetime >= datetime.now()
    ).all()
    return events

@router.get("/search")
def search_events(
    name: str = None,
    category: str = None,
    venue: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(Event).filter(
        Event.event_datetime >= datetime.now()
    )

    if name:
        query = query.filter(
            Event.name.ilike(f"%{name}%")
        )

    if category:
        query = query.filter(
            Event.category.ilike(f"%{category}%")
        )

    if venue:
        query = query.filter(
            Event.venue.ilike(f"%{venue}%")
        )

    return query.all()


@router.post("", status_code=status.HTTP_201_CREATED)
def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    if event_data.event_datetime < datetime.now():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot create an event in the past"
        )

    existing_event = db.query(Event).filter(
        Event.event_code == event_data.event_code
    ).first()

    if existing_event:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Event code already exists"
        )

    event = Event(
        event_code=event_data.event_code,
        name=event_data.name,
        venue=event_data.venue,
        category=event_data.category,
        event_datetime=event_data.event_datetime,
        ticket_price=event_data.ticket_price,
        seats_available=event_data.seats_available
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return {
        "id": event.id,
        "event_code": event.event_code,
        "name": event.name,
        "venue": event.venue,
        "category": event.category,
        "event_datetime": event.event_datetime,
        "ticket_price": event.ticket_price,
        "seats_available": event.seats_available
    }

