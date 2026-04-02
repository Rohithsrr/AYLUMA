from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.models import User
from app.services.ai_service import suggested_routes

router = APIRouter(prefix="/ai", tags=["ai"])


@router.get("/suggested-rides")
def get_suggested_rides(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return {"suggestions": suggested_routes(db, current_user.id)}
