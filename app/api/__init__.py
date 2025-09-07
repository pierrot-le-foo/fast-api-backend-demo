"""API routes module."""

from .auth import router as auth_router
from .users import router as users_router
from .tasks import router as tasks_router
from .health import router as health_router

__all__ = ["auth_router", "users_router", "tasks_router", "health_router"]
