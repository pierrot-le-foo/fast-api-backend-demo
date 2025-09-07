"""Task-related Pydantic schemas for request/response validation."""

from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, Field, ConfigDict


# Type alias for priority levels
PriorityLevel = Literal["low", "medium", "high"]


class TaskBase(BaseModel):
    """Base task schema with common attributes."""
    
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, description="Task description")
    priority: PriorityLevel = Field(default="medium", description="Task priority level")
    due_date: Optional[datetime] = Field(None, description="Task due date")


class TaskCreate(TaskBase):
    """Schema for creating a new task."""
    
    pass  # Inherits all fields from TaskBase


class TaskUpdate(BaseModel):
    """Schema for updating task information."""
    
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[PriorityLevel] = None
    due_date: Optional[datetime] = None


class Task(TaskBase):
    """Schema for task response."""
    
    id: int = Field(..., description="Task ID")
    completed: bool = Field(default=False, description="Whether task is completed")
    created_at: datetime = Field(..., description="Task creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    owner_id: int = Field(..., description="ID of the task owner")
    
    model_config = ConfigDict(from_attributes=True)
