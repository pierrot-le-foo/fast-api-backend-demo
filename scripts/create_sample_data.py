#!/usr/bin/env python3
"""Script to populate the database with sample data for demo purposes."""

from datetime import datetime, timedelta
import sys
import os

# Add app directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, create_tables
from app.crud.user import user as user_crud
from app.crud.task import task as task_crud
from app.schemas.user import UserCreate
from app.schemas.task import TaskCreate


def create_sample_data():
    """Create sample users and tasks for demonstration."""
    
    # Create tables
    create_tables()
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Sample users
        users_data = [
            {
                "username": "demo_user",
                "email": "demo@example.com",
                "full_name": "Demo User",
                "password": "demopassword123",
                "is_active": True
            },
            {
                "username": "john_doe",
                "email": "john@example.com", 
                "full_name": "John Doe",
                "password": "johnpassword123",
                "is_active": True
            },
            {
                "username": "jane_smith",
                "email": "jane@example.com",
                "full_name": "Jane Smith", 
                "password": "janepassword123",
                "is_active": True
            }
        ]
        
        # Create users
        created_users = []
        for user_data in users_data:
            # Check if user already exists
            existing_user = user_crud.get_by_username(db, username=user_data["username"])
            if not existing_user:
                user_in = UserCreate(**user_data)
                user = user_crud.create(db, obj_in=user_in)
                created_users.append(user)
                print(f"✅ Created user: {user.username}")
            else:
                created_users.append(existing_user)
                print(f"👤 User already exists: {existing_user.username}")
        
        # Sample tasks for each user
        tasks_data = [
            {
                "title": "Complete FastAPI tutorial",
                "description": "Go through the official FastAPI tutorial and implement a sample application",
                "priority": "high",
                "due_date": datetime.utcnow() + timedelta(days=3)
            },
            {
                "title": "Review Pydantic documentation",
                "description": "Study Pydantic V2 features and best practices for data validation",
                "priority": "medium",
                "due_date": datetime.utcnow() + timedelta(days=7)
            },
            {
                "title": "Set up CI/CD pipeline",
                "description": "Configure GitHub Actions for automated testing and deployment", 
                "priority": "high",
                "due_date": datetime.utcnow() + timedelta(days=5)
            },
            {
                "title": "Write unit tests",
                "description": "Add comprehensive test coverage for all API endpoints",
                "priority": "medium",
                "due_date": datetime.utcnow() + timedelta(days=10)
            },
            {
                "title": "Update documentation",
                "description": "Improve API documentation with examples and usage guides",
                "priority": "low",
                "due_date": datetime.utcnow() + timedelta(days=14)
            },
            {
                "title": "Optimize database queries",
                "description": "Review and optimize SQLAlchemy queries for better performance",
                "priority": "medium",
                "due_date": datetime.utcnow() + timedelta(days=12)
            }
        ]
        
        # Create tasks for users
        task_count = 0
        for user in created_users:
            # Give each user 2-3 tasks
            user_tasks = tasks_data[task_count:task_count + 3]
            for task_data in user_tasks:
                task_in = TaskCreate(**task_data)
                task = task_crud.create(db, obj_in=task_in, owner_id=user.id)
                print(f"📋 Created task: {task.title} for {user.username}")
            task_count += 2
            
        print(f"\n🎉 Sample data created successfully!")
        print(f"👥 Users created: {len(created_users)}")
        print(f"📋 Tasks created: {len(tasks_data)}")
        print(f"\n🔗 API Documentation: http://localhost:8000/docs")
        print(f"🔗 Alternative docs: http://localhost:8000/redoc")
        print(f"\n🔑 Demo credentials:")
        print(f"   Username: demo_user")
        print(f"   Password: demopassword123")
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    create_sample_data()
