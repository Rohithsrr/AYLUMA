from pydantic import BaseModel


class RideRequestCreate(BaseModel):
    ride_id: int


class RideRequestOut(BaseModel):
    id: int
    ride_id: int
    rider_id: int
    status: str

    class Config:
        from_attributes = True
