from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class EventUpdate(BaseModel):
    event_code: Optional[str] = None
    name: Optional[str] = None
    venue: Optional[str] = None
    category: Optional[str] = None
    event_datetime: Optional[datetime] = None
    ticket_price: Optional[Decimal] = Field(default=None, ge=0)
    seats_available: Optional[int] = Field(default=None, ge=1)