from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.models import User
from app.schemas.auth import FirebaseLoginRequest, TokenResponse
from app.services.firebase_service import verify_firebase_token
from app.services.auth_service import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/firebase-login", response_model=TokenResponse)
def firebase_login(payload: FirebaseLoginRequest, db: Session = Depends(get_db)):
    try:
        decoded = verify_firebase_token(payload.id_token)
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Firebase token verification failed") from exc
    firebase_uid = decoded.get("uid")
    phone = decoded.get("phone_number")
    if not firebase_uid or not phone:
        raise HTTPException(status_code=400, detail="Invalid Firebase token payload")

    user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
    if not user:
        user = User(firebase_uid=firebase_uid, phone=phone, name=payload.name)
        db.add(user)
        db.commit()
        db.refresh(user)

    token = create_access_token(user.id)
    return TokenResponse(access_token=token)
