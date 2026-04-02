from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AY LUMA API"
    environment: str = "development"
    api_v1_prefix: str = "/api/v1"

    database_url: str
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24

    firebase_credentials_path: str = ""
    firebase_mock_mode: bool = False

    razorpay_key_id: str = ""
    razorpay_key_secret: str = ""
    razorpay_mock_mode: bool = False
    google_maps_api_key: str = ""

    default_match_radius_km: float = 5.0
    default_time_window_minutes: int = 15

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)


@lru_cache
def get_settings() -> Settings:
    return Settings()
