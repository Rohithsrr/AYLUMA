from pydantic import BaseModel


class FirebaseLoginRequest(BaseModel):
    id_token: str
    name: str | None = None


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
