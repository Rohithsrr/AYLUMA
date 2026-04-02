from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.models import User, Ride
from app.schemas.user import UserOut
from app.schemas.ride import RideOut
from app.services.ai_service import detect_peak_slots

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/users", response_model=list[UserOut])
def admin_users(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return db.query(User).all()


@router.get("/rides", response_model=list[RideOut])
def admin_rides(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    return db.query(Ride).all()


@router.get("/analytics")
def admin_analytics(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    total_rides = db.query(func.count(Ride.id)).scalar()
    active_users = db.query(func.count(User.id)).filter(User.is_active == True).scalar()
    return {
        "total_rides": total_rides,
        "active_users": active_users,
        "peak_slots": detect_peak_slots(db),
    }
