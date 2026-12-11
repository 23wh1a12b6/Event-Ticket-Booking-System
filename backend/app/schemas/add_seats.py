from pydantic import BaseModel, Field


class AddSeats(BaseModel):
    seats_to_add: int = Field(ge=1)