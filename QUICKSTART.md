# FastAPI Backend Demo - Quick Start

## Prerequisites

- Python 3.11+
- uv package manager (`pip install uv`)

## Quick Start

1. **Navigate to the demo directory:**
   ```bash
   cd demos/fastapi-backend-demo
   ```

2. **Run the demo (installs dependencies and starts server):**
   ```bash
   python run_demo.py
   ```

3. **Access the API:**
   - **API Documentation**: http://localhost:8000/docs
   - **Alternative docs**: http://localhost:8000/redoc
   - **Health check**: http://localhost:8000/health

## Demo Credentials

```
Username: demo_user
Password: demopassword123
```

## API Endpoints Overview

### Authentication
- `POST /api/v1/auth/login` - Login and get JWT token
- `POST /api/v1/auth/test-token` - Test token validity

### Users
- `POST /api/v1/users/` - Create new user
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update current user profile

### Tasks
- `POST /api/v1/tasks/` - Create new task
- `GET /api/v1/tasks/` - Get user's tasks
- `GET /api/v1/tasks/{id}` - Get specific task
- `PUT /api/v1/tasks/{id}` - Update task
- `DELETE /api/v1/tasks/{id}` - Delete task
- `POST /api/v1/tasks/{id}/complete` - Mark task as completed

### Health & Info
- `GET /health` - Health check
- `GET /info` - Application information

## Testing the API

1. **Get JWT Token:**
   ```bash
   curl -X POST "http://localhost:8000/api/v1/auth/login" \
        -H "Content-Type: application/x-www-form-urlencoded" \
        -d "username=demo_user&password=demopassword123"
   ```

2. **Use token for authenticated requests:**
   ```bash
   curl -X GET "http://localhost:8000/api/v1/users/me" \
        -H "Authorization: Bearer YOUR_TOKEN_HERE"
   ```

## Features Demonstrated

- ✅ JWT Authentication with secure password hashing
- ✅ Pydantic V2 data validation and serialization  
- ✅ SQLAlchemy ORM with relationships
- ✅ Type hints throughout the application
- ✅ Automatic OpenAPI documentation generation
- ✅ CRUD operations with proper error handling
- ✅ Database migrations support
- ✅ Security best practices
- ✅ CORS configuration
- ✅ Dependency injection pattern
- ✅ Comprehensive test suite structure

## Manual Setup (Alternative)

If you prefer manual setup:

```bash
# Install dependencies
uv pip install -e .

# Create sample data
python scripts/create_sample_data.py

# Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Development Commands

```bash
# Format code
black .
isort .

# Lint code  
ruff check .
mypy .

# Run tests
pytest

# Install dev dependencies
uv pip install -e ".[dev]"
```
