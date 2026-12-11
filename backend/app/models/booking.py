from sqlalchemy import Column, Integer, ForeignKey, DateTime, Numeric, String, CheckConstraint
from datetime import datetime

from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    __table_args__ = (
        CheckConstraint(
            "ticket_count >= 1",
            name="check_booking_ticket_count_positive"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)

    ticket_count = Column(Integer, nullable=False)
    total_price = Column(Numeric(10, 2), nullable=False)

    booking_datetime = Column(
        DateTime,
        default=datetime.now,
        nullable=False
    )

    status = Column(String(20), nullable=False, default="confirmed")