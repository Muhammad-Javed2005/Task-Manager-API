"""Task CRUD endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db.models.task import Task
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
)
def create_task(task_data: TaskCreate, db: Session = Depends(get_db)) -> TaskResponse:
    """
    Create a new task.

    - **title**: Required, 1-120 characters
    - **description**: Optional, max 1000 characters
    """
    task = Task(
        title=task_data.title,
        description=task_data.description,
        is_completed=False,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return TaskResponse.model_validate(task)


@router.get(
    "",
    response_model=list[TaskResponse],
    status_code=status.HTTP_200_OK,
    summary="List all tasks",
)
def list_tasks(db: Session = Depends(get_db)) -> list[TaskResponse]:
    """
    List all tasks, ordered newest first.

    Returns an empty list if no tasks exist.
    """
    tasks = (
        db.query(Task)
        .order_by(Task.created_at.desc(), Task.id.desc())
        .all()
    )
    return [TaskResponse.model_validate(task) for task in tasks]