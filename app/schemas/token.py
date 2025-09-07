"""Token-related Pydantic schemas for authentication."""

from typing import Optional
from pydantic import BaseModel, Field


class Token(BaseModel):
    """JWT token response schema."""
    
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")


class TokenData(BaseModel):
    """Token data schema for parsing JWT payload."""
    
    username: Optional[str] = Field(None, description="Username from token")
