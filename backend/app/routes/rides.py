from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.config import get_settings
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.models import Ride, User, SearchHistory
from app.schemas.ride import RideCreate, RideOut, RideSearch
from app.services.matching_service import find_matching_rides
from app.services.ai_service import recommend_price, is_peak_time
from app.services.matching_service import haversine_km

settings = get_settings()
router = APIRouter(prefix="/rides", tags=["rides"])


@router.post("", response_model=RideOut)
def create_ride(payload: RideCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ride = Ride(
        driver_id=current_user.id,
        source=payload.source,
        destination=payload.destination,
        source_lat=payload.source_lat,
        source_lng=payload.source_lng,
        destination_lat=payload.destination_lat,
        destination_lng=payload.destination_lng,
        ride_time=payload.ride_time,
        seats_total=payload.seats_total,
        seats_available=payload.seats_total,
        price=payload.price,
    )
    db.add(ride)
    current_user.rides_count += 1
    db.commit()
    db.refresh(ride)
    return ride


@router.get("/mine", response_model=list[RideOut])
def my_rides(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Ride).filter(Ride.driver_id == current_user.id).order_by(Ride.ride_time.desc()).all()


@router.post("/search", response_model=list[RideOut])
def search_rides(payload: RideSearch, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    matches = find_matching_rides(
        db,
        payload.source_lat,
        payload.source_lng,
        payload.destination_lat,
        payload.destination_lng,
        payload.ride_time,
        payload.radius_km,
        settings.default_time_window_minutes,
    )

    history = SearchHistory(
        user_id=current_user.id,
        source=f"{payload.source_lat},{payload.source_lng}",
        destination=f"{payload.destination_lat},{payload.destination_lng}",
    )
    db.add(history)
    db.commit()
    return matches


@router.get("/{ride_id}", response_model=RideOut)
def get_ride(ride_id: int, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    ride = db.query(Ride).filter(Ride.id == ride_id).first()
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    return ride


@router.get("/{ride_id}/price-recommendation")
def price_recommendation(ride_id: int, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    ride = db.query(Ride).filter(Ride.id == ride_id).first()
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    distance = haversine_km(ride.source_lat, ride.source_lng, ride.destination_lat, ride.destination_lng)
    return {"recommended_price": recommend_price(distance, is_peak_time(ride.ride_time))}
