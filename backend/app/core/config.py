from pydantic_settings import BaseSettings
from typing import Optional
import os
import secrets


class Settings(BaseSettings):
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "MPC Engine"
    VERSION: str = "0.1.0"
    
    # Server Settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Database - Use environment variables for credentials
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        "postgresql://mpc_user:secure_password_change_me@localhost/mpc_engine"
    )
    
    # Redis - Use environment variables
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # Manim Settings
    MANIM_OUTPUT_DIR: str = "/tmp/manim_outputs"
    MANIM_QUALITY: str = "medium_quality"  # low_quality, medium_quality, high_quality
    MANIM_FORMAT: str = "mp4"
    MANIM_FPS: int = 30
    MANIM_VENV_PATH: Optional[str] = None  # Override virtual environment path if needed
    
    # Video Storage
    VIDEO_STORAGE_PATH: str = "./static/videos"
    VIDEO_URL_PREFIX: str = "/static/videos"
    
    # Celery - Use environment variables
    CELERY_BROKER_URL: str = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
    CELERY_RESULT_BACKEND: str = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
    
    # CORS - Use environment variable for flexibility
    BACKEND_CORS_ORIGINS: list[str] = os.getenv(
        "BACKEND_CORS_ORIGINS", 
        "http://localhost:3000,http://127.0.0.1:3000,http://localhost:3001,http://127.0.0.1:3001"
    ).split(",")
    
    # Security - Generate secure random keys if not provided
    SECRET_KEY: str = os.getenv("SECRET_KEY") or secrets.token_urlsafe(32)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))
    
    # Additional security settings
    ALLOWED_HOSTS: list[str] = os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() in ("true", "1", "yes")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()