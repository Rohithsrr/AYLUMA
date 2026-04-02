from datetime import datetime
from pydantic import BaseModel, Field


class RideCreate(BaseModel):
    source: str
    destination: str
    source_lat: float
    source_lng: float
    destination_lat: float
    destination_lng: float
    ride_time: datetime
    seats_total: int = Field(gt=0)
    price: float = Field(gt=0)


class RideSearch(BaseModel):
    source_lat: float
    source_lng: float
    destination_lat: float
    destination_lng: float
    ride_time: datetime
    radius_km: float = 5.0


class RideOut(BaseModel):
    id: int
    driver_id: int
    source: str
    destination: str
    ride_time: datetime
    seats_available: int
    price: float

    class Config:
        from_attributes = True
