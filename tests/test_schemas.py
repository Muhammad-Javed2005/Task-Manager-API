"""Tests for Pydantic validation schemas."""

import pytest

from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse


class TestTaskCreate:
    """Tests for TaskCreate schema."""

    def test_valid_task_create(self) -> None:
        """Test creating a valid task."""
        task = TaskCreate(title="Valid Title", description="Valid description")
        assert task.title == "Valid Title"
        assert task.description == "Valid description"

    def test_valid_task_create_title_only(self) -> None:
        """Test creating a valid task with title only."""
        task = TaskCreate(title="Title Only")
        assert task.title == "Title Only"
        assert task.description is None

    def test_title_strips_whitespace(self) -> None:
        """Test that title whitespace is stripped."""
        task = TaskCreate(title="  Trimmed Title  ")
        assert task.title == "Trimmed Title"

    def test_description_strips_whitespace(self) -> None:
        """Test that description whitespace is stripped."""
        task = TaskCreate(title="Title", description="  Trimmed Description  ")
        assert task.description == "Trimmed Description"

    def test_rejects_empty_title(self) -> None:
        """Test that empty title is rejected."""
        with pytest.raises(ValueError, match="at least 1 character"):
            TaskCreate(title="")

    def test_rejects_whitespace_only_title(self) -> None:
        """Test that whitespace-only title is rejected after stripping."""
        with pytest.raises(ValueError, match="at least 1 character"):
            TaskCreate(title="   ")

    def test_rejects_overlong_title(self) -> None:
        """Test that title over 120 characters is rejected."""
        long_title = "x" * 121
        with pytest.raises(ValueError, match="at most 120 characters"):
            TaskCreate(title=long_title)

    def test_accepts_max_length_title(self) -> None:
        """Test that title at exactly 120 characters is accepted."""
        max_title = "x" * 120
        task = TaskCreate(title=max_title)
        assert len(task.title) == 120

    def test_rejects_overlong_description(self) -> None:
        """Test that description over 1000 characters is rejected."""
        long_description = "x" * 1001
        with pytest.raises(ValueError, match="at most 1000 characters"):
            TaskCreate(title="Title", description=long_description)

    def test_accepts_max_length_description(self) -> None:
        """Test that description at exactly 1000 characters is accepted."""
        max_description = "x" * 1000
        task = TaskCreate(title="Title", description=max_description)
        assert len(task.description) == 1000

    def test_rejects_none_title(self) -> None:
        """Test that None title is rejected (required field)."""
        with pytest.raises(ValueError):
            TaskCreate(title=None)  # type: ignore[arg-type]


class TestTaskUpdate:
    """Tests for TaskUpdate schema."""

    def test_valid_update_all_fields(self) -> None:
        """Test updating all fields."""
        update = TaskUpdate(title="New Title", description="New description", is_completed=True)
        assert update.title == "New Title"
        assert update.description == "New description"
        assert update.is_completed is True

    def test_valid_update_single_field(self) -> None:
        """Test updating a single field."""
        update = TaskUpdate(is_completed=True)
        assert update.is_completed is True
        assert update.title is None
        assert update.description is None

    def test_valid_update_title_only(self) -> None:
        """Test updating title only."""
        update = TaskUpdate(title="Updated Title")
        assert update.title == "Updated Title"

    def test_valid_update_description_only(self) -> None:
        """Test updating description only."""
        update = TaskUpdate(description="Updated description")
        assert update.description == "Updated description"

    def test_valid_update_completion_only(self) -> None:
        """Test updating is_completed only."""
        update = TaskUpdate(is_completed=False)
        assert update.is_completed is False

    def test_rejects_empty_update(self) -> None:
        """Test that update with no fields is rejected."""
        with pytest.raises(ValueError, match="At least one field must be provided"):
            TaskUpdate()

    def test_rejects_empty_title(self) -> None:
        """Test that empty title in update is rejected."""
        with pytest.raises(ValueError, match="at least 1 character"):
            TaskUpdate(title="")

    def test_rejects_whitespace_only_title(self) -> None:
        """Test that whitespace-only title in update is rejected."""
        with pytest.raises(ValueError, match="at least 1 character"):
            TaskUpdate(title="   ")

    def test_rejects_overlong_title(self) -> None:
        """Test that title over 120 characters in update is rejected."""
        with pytest.raises(ValueError, match="at most 120 characters"):
            TaskUpdate(title="x" * 121)

    def test_rejects_overlong_description(self) -> None:
        """Test that description over 1000 characters in update is rejected."""
        with pytest.raises(ValueError, match="at most 1000 characters"):
            TaskUpdate(description="x" * 1001)

    def test_strips_whitespace_on_update(self) -> None:
        """Test that whitespace is stripped on update fields."""
        update = TaskUpdate(title="  Trimmed  ", description="  Desc  ")
        assert update.title == "Trimmed"
        assert update.description == "Desc"


class TestTaskResponse:
    """Tests for TaskResponse schema."""

    def test_response_from_orm(self) -> None:
        """Test creating response from ORM model (from_attributes)."""
        from datetime import datetime, timezone

        from app.db.models.task import Task

        orm_task = Task(
            id=1,
            title="Test Task",
            description="Test Description",
            is_completed=True,
            created_at=datetime(2026, 12, 3, 12, 0, 0, tzinfo=timezone.utc),
            updated_at=datetime(2026, 12, 3, 12, 30, 0, tzinfo=timezone.utc),
        )

        response = TaskResponse.model_validate(orm_task)
        assert response.id == 1
        assert response.title == "Test Task"
        assert response.description == "Test Description"
        assert response.is_completed is True
        assert response.created_at == datetime(2026, 12, 3, 12, 0, 0, tzinfo=timezone.utc)
        assert response.updated_at == datetime(2026, 12, 3, 12, 30, 0, tzinfo=timezone.utc)

    def test_response_with_none_description(self) -> None:
        """Test response with None description."""
        from datetime import datetime, timezone

        from app.db.models.task import Task

        orm_task = Task(
            id=2,
            title="No Description",
            description=None,
            is_completed=False,
            created_at=datetime(2026, 12, 3, 12, 0, 0, tzinfo=timezone.utc),
            updated_at=datetime(2026, 12, 3, 12, 0, 0, tzinfo=timezone.utc),
        )

        response = TaskResponse.model_validate(orm_task)
        assert response.description is None