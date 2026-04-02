from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.models import RideRequest, Ride, User
from app.schemas.ride_request import RideRequestCreate, RideRequestOut

router = APIRouter(prefix="/ride-requests", tags=["ride-requests"])


@router.post("", response_model=RideRequestOut)
def create_request(payload: RideRequestCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ride = db.query(Ride).filter(Ride.id == payload.ride_id, Ride.is_active == True).first()
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    if ride.seats_available <= 0:
        raise HTTPException(status_code=400, detail="No seats available")

    req = RideRequest(ride_id=payload.ride_id, rider_id=current_user.id)
    db.add(req)
    db.commit()
    db.refresh(req)
    return req
