import firebase_admin
from firebase_admin import credentials, auth
from app.core.config import get_settings


settings = get_settings()


def _ensure_firebase_initialized() -> None:
    if settings.firebase_mock_mode:
        return
    if firebase_admin._apps:
        return
    if not settings.firebase_credentials_path:
        raise ValueError("FIREBASE_CREDENTIALS_PATH is required unless FIREBASE_MOCK_MODE=true")
    cred = credentials.Certificate(settings.firebase_credentials_path)
    firebase_admin.initialize_app(cred)


def verify_firebase_token(id_token: str) -> dict:
    if settings.firebase_mock_mode:
        # Local development helper token format: mock:<phone_number>
        if not id_token.startswith("mock:"):
            raise ValueError("In mock mode, id_token must start with 'mock:'")
        phone = id_token.split("mock:", 1)[1]
        return {"uid": f"mock_{phone}", "phone_number": phone}

    _ensure_firebase_initialized()
    return auth.verify_id_token(id_token)
