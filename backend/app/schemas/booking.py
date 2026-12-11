from pydantic import BaseModel, Field, AliasChoices


class BookingCreate(BaseModel):
    ticket_count: int = Field(
        ge=1,
        validation_alias=AliasChoices("ticket_count", "tickets")
    )