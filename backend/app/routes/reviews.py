from sqlalchemy import func
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.models import Review, User
from app.schemas.review import ReviewCreate

router = APIRouter(prefix="/reviews", tags=["reviews"])


@router.post("")
def create_review(payload: ReviewCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    review = Review(
        ride_id=payload.ride_id,
        reviewer_id=current_user.id,
        reviewed_user_id=payload.reviewed_user_id,
        rating=payload.rating,
        comment=payload.comment,
    )
    db.add(review)
    db.commit()

    avg_rating = db.query(func.avg(Review.rating)).filter(Review.reviewed_user_id == payload.reviewed_user_id).scalar()
    reviewed_user = db.query(User).filter(User.id == payload.reviewed_user_id).first()
    reviewed_user.rating = float(avg_rating or 5.0)
    db.commit()
    return {"status": "success"}
