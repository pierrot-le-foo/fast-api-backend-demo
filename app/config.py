"""Configuration settings for the FastAPI application."""

from typing import List, Optional
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with type validation."""
    
    # Application settings
    app_name: str = Field(default="FastAPI Backend Demo", description="Application name")
    version: str = Field(default="0.1.0", description="Application version")
    debug: bool = Field(default=False, description="Debug mode")
    
    # Database settings
    database_url: str = Field(default="sqlite:///./demo.db", description="Database URL")
    
    # Security settings
    secret_key: str = Field(description="Secret key for JWT tokens")
    algorithm: str = Field(default="HS256", description="JWT algorithm")
    access_token_expire_minutes: int = Field(default=30, description="Token expiry time")
    
    # CORS settings
    cors_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:3001"],
        description="Allowed CORS origins"
    )
    
    # API settings
    api_v1_prefix: str = Field(default="/api/v1", description="API v1 prefix")
    
    class Config:
        """Pydantic configuration."""
        env_file = ".env"


# Create settings instance
settings = Settings()
