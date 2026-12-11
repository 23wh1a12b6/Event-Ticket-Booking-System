from pydantic import BaseModel, Field, AliasChoices


class AddSeats(BaseModel):
    seats_to_add: int = Field(
        ge=1,
        validation_alias=AliasChoices("seats_to_add", "seats")
    )