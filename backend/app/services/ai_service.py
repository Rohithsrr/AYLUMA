from datetime import time
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.models.models import SearchHistory, Ride


def suggested_routes(db: Session, user_id: int):
    results = (
        db.query(SearchHistory.source, SearchHistory.destination, func.count(SearchHistory.id).label("cnt"))
        .filter(SearchHistory.user_id == user_id)
        .group_by(SearchHistory.source, SearchHistory.destination)
        .order_by(func.count(SearchHistory.id).desc())
        .limit(5)
        .all()
    )
    return [{"source": r[0], "destination": r[1], "search_count": r[2]} for r in results]


def recommend_price(distance_km: float, is_peak: bool) -> float:
    base_fare = 20
    per_km = 8
    multiplier = 1.2 if is_peak else 1.0
    return round((base_fare + distance_km * per_km) * multiplier, 2)


def is_peak_time(ride_time_obj) -> bool:
    t = ride_time_obj.time()
    morning_peak = time(7, 30) <= t <= time(10, 30)
    evening_peak = time(17, 0) <= t <= time(21, 0)
    return morning_peak or evening_peak


def detect_peak_slots(db: Session):
    hours = db.query(func.extract("hour", Ride.ride_time).label("hr"), func.count(Ride.id).label("cnt")).group_by("hr").order_by(func.count(Ride.id).desc()).limit(3).all()
    return [{"hour": int(h.hr), "rides": h.cnt} for h in hours]
