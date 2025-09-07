# FastAPI Backend Demo

A comprehensive FastAPI application demonstrating modern Python backend development practices with type safety, automatic documentation, and best practices.

## Features

- 🚀 **FastAPI** with automatic OpenAPI documentation
- 🔒 **JWT Authentication** with secure password hashing
- 📊 **SQLAlchemy** ORM with async support
- 🎯 **Pydantic V2** for data validation and serialization
- 📝 **Type hints** throughout the application
- 🧪 **Pytest** for comprehensive testing
- 🎨 **Code formatting** with Black and isort
- 🔍 **Static analysis** with mypy and ruff
- 📋 **Database migrations** with Alembic
- 🌍 **CORS** support for frontend integration

## Quick Start

### Prerequisites

- Python 3.11+
- uv package manager

### Installation

1. Create and activate a virtual environment:
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. Install dependencies:
```bash
uv pip install -e .
```

3. Install development dependencies:
```bash
uv pip install -e ".[dev]"
```

4. Create environment file:
```bash
# Create .env file with required settings
echo "SECRET_KEY=your-secret-key-here-change-this-in-production" > .env

# For production, generate a secure secret key:
# python -c "import secrets; print(secrets.token_urlsafe(32))"
```

5. Run the application:
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

6. Open your browser and navigate to:
   - API Documentation: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc
   - Health check: http://localhost:8000/health

## API Documentation

The FastAPI application automatically generates interactive API documentation available at `/docs` (Swagger UI) and `/redoc` (ReDoc).

## API Usage Examples

Here are some practical curl examples to interact with the API:

### 1. Health Check
```bash
# Check if the API is running
curl http://localhost:8000/health

# Get application information
curl http://localhost:8000/info
```

### 2. User Registration and Authentication
```bash
# Register a new user
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "full_name": "John Doe",
    "password": "secretpassword123"
  }'

# Login to get access token
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=johndoe&password=secretpassword123"

# Test token (replace YOUR_TOKEN with the actual token)
curl -X POST "http://localhost:8000/api/v1/auth/test-token" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### 3. User Profile Management
```bash
# Get current user profile
curl -X GET "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Update current user profile
curl -X PUT "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "John Doe Updated",
    "email": "john.updated@example.com"
  }'
```

### 4. Task Management
```bash
# Create a new task
curl -X POST "http://localhost:8000/api/v1/tasks/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete FastAPI tutorial",
    "description": "Learn how to build APIs with FastAPI",
    "completed": false
  }'

# Get all tasks
curl -X GET "http://localhost:8000/api/v1/tasks/" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Get completed tasks only
curl -X GET "http://localhost:8000/api/v1/tasks/completed" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Get pending tasks only
curl -X GET "http://localhost:8000/api/v1/tasks/pending" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Get a specific task (replace 1 with actual task ID)
curl -X GET "http://localhost:8000/api/v1/tasks/1" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Update a task
curl -X PUT "http://localhost:8000/api/v1/tasks/1" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete FastAPI tutorial - Updated",
    "description": "Learn advanced FastAPI concepts",
    "completed": false
  }'

# Mark a task as completed
curl -X POST "http://localhost:8000/api/v1/tasks/1/complete" \
  -H "Authorization: Bearer YOUR_TOKEN"

# Delete a task
curl -X DELETE "http://localhost:8000/api/v1/tasks/1" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### 5. Example Workflow
```bash
# 1. Register and login
TOKEN=$(curl -s -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=johndoe&password=secretpassword123" | \
  python3 -c "import sys, json; print(json.load(sys.stdin)['access_token'])")

# 2. Create a task using the token
curl -X POST "http://localhost:8000/api/v1/tasks/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Learn FastAPI",
    "description": "Complete the FastAPI tutorial"
  }'

# 3. List all tasks
curl -X GET "http://localhost:8000/api/v1/tasks/" \
  -H "Authorization: Bearer $TOKEN"
```

**Note**: Replace `YOUR_TOKEN` with the actual JWT token received from the login endpoint. Tokens expire after 30 minutes by default.

## Project Structure

```
app/
├── __init__.py
├── main.py              # FastAPI application entry point
├── config.py            # Configuration settings
├── database.py          # Database connection and session
├── dependencies.py      # Dependency injection
├── models/              # SQLAlchemy models
├── schemas/             # Pydantic schemas
├── crud/                # Database operations
├── api/                 # API routes
├── core/                # Core functionality (auth, security)
└── tests/               # Test suite
```

## Development

### Code Quality

```bash
# Format code
uv run black .
uv run isort .

# Lint code
uv run ruff check .
uv run mypy .

# Run tests
uv run pytest
```

### Database Migrations

```bash
# Create migration
uv run alembic revision --autogenerate -m "Description"

# Apply migrations
uv run alembic upgrade head
```

## Technologies Showcased

- **FastAPI**: Modern, fast web framework for building APIs
- **Pydantic V2**: Data validation using Python type annotations
- **SQLAlchemy**: Async ORM for database operations
- **JWT**: Secure authentication and authorization
- **Type Safety**: Full type coverage with mypy
- **Testing**: Comprehensive test suite with pytest
- **Code Quality**: Automated formatting and linting
