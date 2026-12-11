from pydantic import BaseModel, Field


class BookingCreate(BaseModel):
    ticket_count: int = Field(ge=1)