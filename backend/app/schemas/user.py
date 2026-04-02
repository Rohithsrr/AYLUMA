from pydantic import BaseModel


class UserOut(BaseModel):
    id: int
    name: str | None
    phone: str
    rating: float
    rides_count: int

    class Config:
        from_attributes = True
