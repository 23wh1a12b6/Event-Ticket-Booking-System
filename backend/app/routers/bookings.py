from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models import Booking, Event
from app.database import get_db
from app.dependencies import get_current_user
from fastapi import HTTPException, status
from datetime import datetime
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
@router.post("/{booking_id}/cancel")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )

    if booking.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only cancel your own bookings"
        )

    if booking.status == "cancelled":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Booking is already cancelled"
        )

    event = db.query(Event).filter(
        Event.id == booking.event_id
    ).first()

    if event.event_datetime <= datetime.now():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot cancel booking after event has started"
        )

    event.seats_available += booking.ticket_count
    booking.status = "cancelled"

    db.commit()
    db.refresh(booking)

    return {
        "message": "Booking cancelled successfully",
        "booking_id": booking.id,
        "status": booking.status
    }