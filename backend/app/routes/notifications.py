from fastapi import APIRouter, Depends
from app.core.security import get_current_user
from app.models.models import User

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("")
def list_notifications(current_user: User = Depends(get_current_user)):
    return {
        "user_id": current_user.id,
        "notifications": [
            {"id": 1, "title": "Ride Reminder", "message": "Your ride starts in 30 minutes."},
            {"id": 2, "title": "Payment Success", "message": "Your booking payment was verified."},
        ],
    }
