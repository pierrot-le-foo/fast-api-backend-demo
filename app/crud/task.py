"""Task CRUD operations."""

from typing import Optional, List
from sqlalchemy.orm import Session

from ..models.task import Task
from ..schemas.task import TaskCreate, TaskUpdate


class CRUDTask:
    """CRUD operations for Task model."""
    
    def get(self, db: Session, id: int) -> Optional[Task]:
        """Get task by ID."""
        return db.query(Task).filter(Task.id == id).first()
    
    def get_multi(
        self, 
        db: Session, 
        skip: int = 0, 
        limit: int = 100,
        owner_id: Optional[int] = None
    ) -> List[Task]:
        """Get multiple tasks with pagination and optional owner filter."""
        query = db.query(Task)
        if owner_id:
            query = query.filter(Task.owner_id == owner_id)
        return query.offset(skip).limit(limit).all()
    
    def get_by_owner(
        self, 
        db: Session, 
        owner_id: int, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[Task]:
        """Get tasks by owner ID."""
        return (
            db.query(Task)
            .filter(Task.owner_id == owner_id)
            .offset(skip)
            .limit(limit)
            .all()
        )
    
    def create(self, db: Session, obj_in: TaskCreate, owner_id: int) -> Task:
        """Create new task."""
        db_obj = Task(
            title=obj_in.title,
            description=obj_in.description,
            priority=obj_in.priority,
            due_date=obj_in.due_date,
            owner_id=owner_id,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def update(self, db: Session, db_obj: Task, obj_in: TaskUpdate) -> Task:
        """Update existing task."""
        update_data = obj_in.model_dump(exclude_unset=True)
        
        for field, value in update_data.items():
            setattr(db_obj, field, value)
            
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def delete(self, db: Session, id: int) -> Optional[Task]:
        """Delete task by ID."""
        obj = db.query(Task).filter(Task.id == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj
    
    def mark_completed(self, db: Session, id: int) -> Optional[Task]:
        """Mark task as completed."""
        obj = db.query(Task).filter(Task.id == id).first()
        if obj:
            obj.completed = True
            db.add(obj)
            db.commit()
            db.refresh(obj)
        return obj
    
    def get_completed_tasks(self, db: Session, owner_id: int) -> List[Task]:
        """Get all completed tasks for a user."""
        return (
            db.query(Task)
            .filter(Task.owner_id == owner_id, Task.completed == True)
            .all()
        )
    
    def get_pending_tasks(self, db: Session, owner_id: int) -> List[Task]:
        """Get all pending tasks for a user."""
        return (
            db.query(Task)
            .filter(Task.owner_id == owner_id, Task.completed == False)
            .all()
        )


task = CRUDTask()
