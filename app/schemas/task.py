"""Pydantic validation schemas for Task API."""

from datetime import datetime
from typing import Annotated, Optional

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        json_schema_extra={
            "example": {
                "title": "Read FastAPI documentation",
                "description": "Review routing and dependency injection",
            }
        },
    )

    title: Annotated[str, StringConstraints(min_length=1, max_length=120, strip_whitespace=True)]
    description: Annotated[Optional[str], StringConstraints(max_length=1000)] = None


class TaskUpdate(BaseModel):
    """Schema for partially updating an existing task.

    At least one field must be provided.
    """

    model_config = ConfigDict(
        str_strip_whitespace=True,
        json_schema_extra={
            "example": {
                "title": "Updated title",
                "is_completed": True,
            }
        },
    )

    title: Annotated[Optional[str], StringConstraints(min_length=1, max_length=120, strip_whitespace=True)] = None
    description: Annotated[Optional[str], StringConstraints(max_length=1000)] = None
    is_completed: Optional[bool] = None

    def model_post_init(self, __context) -> None:
        """Validate that at least one field is provided."""
        if all(v is None for v in [self.title, self.description, self.is_completed]):
            raise ValueError("At least one field must be provided for update")


class TaskResponse(BaseModel):
    """Schema for task responses (read operations)."""

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "title": "Read FastAPI documentation",
                "description": "Review routing and dependency injection",
                "is_completed": False,
                "created_at": "2026-12-03T12:00:00Z",
                "updated_at": "2026-12-03T12:00:00Z",
            }
        },
    )

    id: int
    title: str
    description: Optional[str]
    is_completed: bool
    created_at: datetime
    updated_at: datetime