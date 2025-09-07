"""Task management routes."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas.task import Task, TaskCreate, TaskUpdate
from ..schemas.user import User
from ..crud.task import task as task_crud
from ..dependencies import get_current_active_user

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: TaskCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Task:
    """
    Create new task for current user.
    
    Args:
        task_in: Task creation data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Task: Created task
    """
    task = task_crud.create(db, obj_in=task_in, owner_id=current_user.id)
    return task


@router.get("/", response_model=List[Task])
def read_tasks(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> List[Task]:
    """
    Retrieve current user's tasks.
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        List[Task]: List of user's tasks
    """
    tasks = task_crud.get_by_owner(db, owner_id=current_user.id, skip=skip, limit=limit)
    return tasks


@router.get("/completed", response_model=List[Task])
def read_completed_tasks(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> List[Task]:
    """
    Retrieve current user's completed tasks.
    
    Args:
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        List[Task]: List of completed tasks
    """
    tasks = task_crud.get_completed_tasks(db, owner_id=current_user.id)
    return tasks


@router.get("/pending", response_model=List[Task])
def read_pending_tasks(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> List[Task]:
    """
    Retrieve current user's pending tasks.
    
    Args:
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        List[Task]: List of pending tasks
    """
    tasks = task_crud.get_pending_tasks(db, owner_id=current_user.id)
    return tasks


@router.get("/{task_id}", response_model=Task)
def read_task(
    task_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Task:
    """
    Get a specific task by ID.
    
    Args:
        task_id: Task ID to retrieve
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Task: Task data
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    task = task_crud.get(db, id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    return task


@router.put("/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    task_in: TaskUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Task:
    """
    Update a task.
    
    Args:
        task_id: Task ID to update
        task_in: Task update data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Task: Updated task data
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    task = task_crud.get(db, id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    task = task_crud.update(db, db_obj=task, obj_in=task_in)
    return task


@router.post("/{task_id}/complete", response_model=Task)
def complete_task(
    task_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Task:
    """
    Mark a task as completed.
    
    Args:
        task_id: Task ID to complete
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Task: Completed task data
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    task = task_crud.get(db, id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    task = task_crud.mark_completed(db, id=task_id)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a task.
    
    Args:
        task_id: Task ID to delete
        current_user: Current authenticated user
        db: Database session
        
    Raises:
        HTTPException: If task not found or doesn't belong to user
    """
    task = task_crud.get(db, id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    task_crud.delete(db, id=task_id)
