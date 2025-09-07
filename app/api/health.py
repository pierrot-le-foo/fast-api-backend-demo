"""Health check routes for monitoring application status."""

from datetime import datetime
from typing import Dict, Any

from fastapi import APIRouter
from pydantic import BaseModel

from ..config import settings

router = APIRouter(tags=["health"])


class HealthCheck(BaseModel):
    """Health check response model."""
    
    status: str
    message: str
    timestamp: datetime
    version: str
    environment: str


@router.get("/health", response_model=HealthCheck)
def health_check() -> HealthCheck:
    """
    Health check endpoint to verify API is running.
    
    Returns:
        HealthCheck: Application health status
    """
    return HealthCheck(
        status="healthy",
        message="FastAPI Backend Demo is running successfully",
        timestamp=datetime.utcnow(),
        version=settings.version,
        environment="development" if settings.debug else "production"
    )


@router.get("/info")
def app_info() -> Dict[str, Any]:
    """
    Get application information.
    
    Returns:
        Dict[str, Any]: Application metadata
    """
    return {
        "name": settings.app_name,
        "version": settings.version,
        "description": "FastAPI backend demo showcasing modern Python API development",
        "docs_url": "/docs",
        "redoc_url": "/redoc",
        "features": [
            "JWT Authentication",
            "SQLAlchemy ORM", 
            "Pydantic V2 Validation",
            "Type Safety",
            "Automatic API Documentation",
            "CRUD Operations",
            "User Management",
            "Task Management",
            "Security Best Practices"
        ],
        "technologies": {
            "framework": "FastAPI",
            "orm": "SQLAlchemy",
            "validation": "Pydantic V2",
            "authentication": "JWT",
            "database": "SQLite (demo)",
            "documentation": "OpenAPI/Swagger"
        }
    }
