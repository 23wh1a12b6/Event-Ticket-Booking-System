
from datetime import datetime
from app.schemas.event_update import EventUpdate
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.add_seats import AddSeats
from app.database import get_db
# from app.models import Event
from app.dependencies import get_current_user, require_admin
from app.schemas.event import EventCreate
from app.models import Booking, Event
from app.schemas.booking import BookingCreate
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
    start_date: datetime = None,
    end_date: datetime = None,
    min_price: float = None,
    max_price: float = None,
    db: Session = Depends(get_db)
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="Start date must be before or equal to end date"
        )
    if (
        min_price is not None
        and max_price is not None
        and min_price > max_price
    ):
        raise HTTPException(
            status_code=422,
            detail="Minimum price must be less than or equal to maximum price"
        )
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
    if start_date:
        query = query.filter(
            Event.event_datetime >= start_date
        )
    if min_price is not None:
        query = query.filter(
            Event.ticket_price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            Event.ticket_price <= max_price
        )

    if end_date:
        query = query.filter(
            Event.event_datetime <= end_date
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
@router.put("/{event_id}")
def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    update_data = event_data.model_dump(exclude_unset=True)

    if "event_datetime" in update_data:
        if update_data["event_datetime"] < datetime.now():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot update event to a past date"
            )

    if "event_code" in update_data:
        existing_event = db.query(Event).filter(
            Event.event_code == update_data["event_code"],
            Event.id != event_id
        ).first()

        if existing_event:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Event code already exists"
            )

    for field, value in update_data.items():
        setattr(event, field, value)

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
@router.delete("/{event_id}")
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    existing_booking = db.query(Booking).filter(
    Booking.event_id == event_id
).first()

    if existing_booking:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete an event with existing bookings"
        )

    db.delete(event)
    db.commit()

    return {
        "message": "Event deleted successfully"
    }
@router.post("/{event_id}/add-seats")
def add_seats(
    event_id: int,
    seat_data: AddSeats,
    db: Session = Depends(get_db),
    current_admin=Depends(require_admin)
):
    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    event.seats_available += seat_data.seats_to_add

    db.commit()
    db.refresh(event)

    return {
        "message": "Seats added successfully",
        "event_id": event.id,
        "seats_available": event.seats_available
    }
@router.post("/{event_id}/book", status_code=status.HTTP_201_CREATED)
def book_tickets(
    event_id: int,
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    event = db.query(Event).filter(
        Event.id == event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    if event.event_datetime < datetime.now():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot book tickets for a past event"
        )

    if booking_data.ticket_count > event.seats_available:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not enough seats available"
        )

    total_price = event.ticket_price * booking_data.ticket_count

    booking = Booking(
        user_id=current_user.id,
        event_id=event.id,
        ticket_count=booking_data.ticket_count,
        total_price=total_price,
        status="confirmed"
    )

    event.seats_available -= booking_data.ticket_count

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {
        "id": booking.id,
        "event_id": booking.event_id,
        "ticket_count": booking.ticket_count,
        "total_price": booking.total_price,
        "status": booking.status
    }
