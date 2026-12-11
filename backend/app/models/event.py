from sqlalchemy import Column, DateTime, Integer, Numeric, String

from app.database import Base
from sqlalchemy import CheckConstraint, Column, DateTime, Integer, Numeric, String

class Event(Base):
    __tablename__ = "events"
    __table_args__ = (
    CheckConstraint(
        "seats_available >= 1",
        name="check_event_seats_positive"
    ),
    CheckConstraint(
        "ticket_price >= 0",
        name="check_event_ticket_price_non_negative"
    ),
)

    id = Column(Integer, primary_key=True, index=True)
    event_code = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    venue = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False)
    event_datetime = Column(DateTime, nullable=False)
    ticket_price = Column(Numeric(10, 2), nullable=False)
    seats_available = Column(Integer, nullable=False)