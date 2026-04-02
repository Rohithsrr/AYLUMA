from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    ride_id: int
    reviewed_user_id: int
    rating: float = Field(ge=1, le=5)
    comment: str | None = None
