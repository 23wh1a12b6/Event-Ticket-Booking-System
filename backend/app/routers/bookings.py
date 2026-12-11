from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models import Booking, Event
from app.database import get_db
from app.dependencies import get_current_user

router = APIRouter()


@router.get("/me")
@router.get("/me")
def get_my_bookings(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    bookings = db.query(Booking, Event).join(
        Event,
        Booking.event_id == Event.id
    ).filter(
        Booking.user_id == current_user.id
    ).all()

    return [
        {
            "id": booking.id,
            "event_id": event.id,
            "event_name": event.name,
            "venue": event.venue,
            "event_datetime": event.event_datetime,
            "ticket_count": booking.ticket_count,
            "total_price": booking.total_price,
            "booking_datetime": booking.booking_datetime,
            "status": booking.status
        }
        for booking, event in bookings
    ]