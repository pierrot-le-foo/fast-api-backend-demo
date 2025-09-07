"""Main FastAPI application module."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .database import create_tables
from .api.auth import router as auth_router
from .api.users import router as users_router
from .api.tasks import router as tasks_router
from .api.health import router as health_router

# Create database tables
create_tables()

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="""
    ## FastAPI Backend Demo

    A comprehensive FastAPI application demonstrating modern Python backend development practices.

    ### Features

    * 🔐 **JWT Authentication** - Secure user authentication with JSON Web Tokens
    * 👥 **User Management** - Complete user registration, profile management
    * ✅ **Task Management** - Full CRUD operations for todo/task management
    * 📊 **Type Safety** - Full type coverage with Pydantic V2 and mypy
    * 📝 **Automatic Documentation** - Interactive API docs with Swagger UI
    * 🛡️ **Security** - Password hashing, input validation, authorization
    * 🗄️ **Database** - SQLAlchemy ORM with migrations support

    ### Technologies

    * **FastAPI** - Modern, fast web framework for building APIs
    * **Pydantic V2** - Data validation using Python type annotations  
    * **SQLAlchemy** - SQL toolkit and Object-Relational Mapping
    * **JWT** - JSON Web Tokens for secure authentication
    * **Uvicorn** - Lightning-fast ASGI server
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health_router)
app.include_router(auth_router, prefix=settings.api_v1_prefix)
app.include_router(users_router, prefix=settings.api_v1_prefix)
app.include_router(tasks_router, prefix=settings.api_v1_prefix)


@app.get("/")
def root():
    """
    Root endpoint with welcome message and API information.
    
    Returns:
        dict: Welcome message and links to documentation
    """
    return {
        "message": "Welcome to FastAPI Backend Demo! 🚀",
        "description": "A comprehensive API demonstrating modern Python backend development",
        "version": settings.version,
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health",
        "info": "/info",
        "features": [
            "JWT Authentication",
            "User Management", 
            "Task Management",
            "Type Safety",
            "Automatic Documentation",
            "Security Best Practices"
        ]
    }
