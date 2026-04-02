from datetime import timedelta
from math import radians, sin, cos, sqrt, atan2
from sqlalchemy.orm import Session
from app.models.models import Ride


EARTH_RADIUS_KM = 6371


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    d_lat = radians(lat2 - lat1)
    d_lon = radians(lon2 - lon1)
    a = sin(d_lat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(d_lon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * atan2(sqrt(a), sqrt(1 - a))


def find_matching_rides(db: Session, source_lat: float, source_lng: float, destination_lat: float, destination_lng: float, ride_time, radius_km: float, window_minutes: int):
    start = ride_time - timedelta(minutes=window_minutes)
    end = ride_time + timedelta(minutes=window_minutes)
    candidates = db.query(Ride).filter(Ride.ride_time.between(start, end), Ride.is_active == True, Ride.seats_available > 0).all()

    scored = []
    for ride in candidates:
        src_dist = haversine_km(source_lat, source_lng, ride.source_lat, ride.source_lng)
        dst_dist = haversine_km(destination_lat, destination_lng, ride.destination_lat, ride.destination_lng)
        if src_dist <= radius_km and dst_dist <= radius_km:
            scored.append((src_dist + dst_dist, ride))

    scored.sort(key=lambda x: (x[0], x[1].price))
    return [ride for _, ride in scored]
