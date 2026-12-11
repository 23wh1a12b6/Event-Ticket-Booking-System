from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class EventCreate(BaseModel):
    event_code: str
    name: str
    venue: str
    category: str
    event_datetime: datetime
    ticket_price: Decimal = Field(ge=0)
    seats_available: int = Field(ge=1)