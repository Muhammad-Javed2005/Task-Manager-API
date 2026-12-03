"""Tests for task CRUD endpoints."""

from fastapi.testclient import TestClient


class TestCreateTask:
    """Tests for POST /api/v1/tasks/ endpoint."""

    def test_create_task_valid(self, client: TestClient) -> None:
        """Test creating a valid task with title and description."""
        response = client.post(
            "/api/v1/tasks/",
            json={"title": "Test Task", "description": "Test Description"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Test Task"
        assert data["description"] == "Test Description"
        assert data["is_completed"] is False
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_task_title_only(self, client: TestClient) -> None:
        """Test creating a task with only title."""
        response = client.post("/api/v1/tasks/", json={"title": "Title Only"})
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Title Only"
        assert data["description"] is None
        assert data["is_completed"] is False

    def test_create_task_strips_whitespace(self, client: TestClient) -> None:
        """Test that title and description whitespace is stripped."""
        response = client.post(
            "/api/v1/tasks/",
            json={"title": "  Trimmed Title  ", "description": "  Trimmed Desc  "},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Trimmed Title"
        assert data["description"] == "Trimmed Desc"

    def test_create_task_rejects_empty_title(self, client: TestClient) -> None:
        """Test that empty title is rejected with 422."""
        response = client.post("/api/v1/tasks/", json={"title": "", "description": "Desc"})
        assert response.status_code == 422

    def test_create_task_rejects_whitespace_only_title(self, client: TestClient) -> None:
        """Test that whitespace-only title is rejected with 422."""
        response = client.post("/api/v1/tasks/", json={"title": "   ", "description": "Desc"})
        assert response.status_code == 422

    def test_create_task_rejects_overlong_title(self, client: TestClient) -> None:
        """Test that title over 120 characters is rejected with 422."""
        long_title = "x" * 121
        response = client.post("/api/v1/tasks/", json={"title": long_title})
        assert response.status_code == 422

    def test_create_task_accepts_max_length_title(self, client: TestClient) -> None:
        """Test that title at exactly 120 characters is accepted."""
        max_title = "x" * 120
        response = client.post("/api/v1/tasks/", json={"title": max_title})
        assert response.status_code == 201
        assert len(response.json()["title"]) == 120

    def test_create_task_rejects_overlong_description(self, client: TestClient) -> None:
        """Test that description over 1000 characters is rejected with 422."""
        long_description = "x" * 1001
        response = client.post(
            "/api/v1/tasks/", json={"title": "Title", "description": long_description}
        )
        assert response.status_code == 422

    def test_create_task_accepts_max_length_description(self, client: TestClient) -> None:
        """Test that description at exactly 1000 characters is accepted."""
        max_description = "x" * 1000
        response = client.post(
            "/api/v1/tasks/", json={"title": "Title", "description": max_description}
        )
        assert response.status_code == 201
        assert len(response.json()["description"]) == 1000

    def test_create_task_rejects_missing_title(self, client: TestClient) -> None:
        """Test that missing title is rejected with 422."""
        response = client.post("/api/v1/tasks/", json={"description": "Desc"})
        assert response.status_code == 422


class TestListTasks:
    """Tests for GET /api/v1/tasks/ endpoint."""

    def test_list_tasks_empty(self, client: TestClient) -> None:
        """Test listing tasks when database is empty."""
        response = client.get("/api/v1/tasks/")
        assert response.status_code == 200
        assert response.json() == []

    def test_list_tasks_single(self, client: TestClient) -> None:
        """Test listing tasks with one task."""
        # Create a task first
        create_response = client.post("/api/v1/tasks/", json={"title": "Single Task"})
        assert create_response.status_code == 201

        # List tasks
        response = client.get("/api/v1/tasks/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == "Single Task"

    def test_list_tasks_multiple_newest_first(self, client: TestClient) -> None:
        """Test that tasks are ordered newest first (by created_at desc, then id desc)."""
        # Create multiple tasks
        client.post("/api/v1/tasks/", json={"title": "First Task"})
        client.post("/api/v1/tasks/", json={"title": "Second Task"})
        client.post("/api/v1/tasks/", json={"title": "Third Task"})

        response = client.get("/api/v1/tasks/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        # Newest first: Third, Second, First
        assert data[0]["title"] == "Third Task"
        assert data[1]["title"] == "Second Task"
        assert data[2]["title"] == "First Task"

    def test_list_tasks_returns_all_fields(self, client: TestClient) -> None:
        """Test that list response includes all TaskResponse fields."""
        client.post(
            "/api/v1/tasks/",
            json={"title": "Full Task", "description": "Full Description"},
        )

        response = client.get("/api/v1/tasks/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        task = data[0]
        assert "id" in task
        assert "title" in task
        assert "description" in task
        assert "is_completed" in task
        assert "created_at" in task
        assert "updated_at" in task


class TestTaskIntegration:
    """Integration tests for task CRUD flow."""

    def test_create_then_list(self, client: TestClient) -> None:
        """Test creating tasks and verifying they appear in list."""
        # Create three tasks
        client.post("/api/v1/tasks/", json={"title": "Task A"})
        client.post("/api/v1/tasks/", json={"title": "Task B", "description": "Desc B"})
        client.post("/api/v1/tasks/", json={"title": "Task C"})

        # List and verify
        response = client.get("/api/v1/tasks/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3

        # Verify all titles present (newest first: C, B, A)
        titles = [t["title"] for t in data]
        assert titles == ["Task C", "Task B", "Task A"]

        # Verify descriptions
        task_b = next(t for t in data if t["title"] == "Task B")
        assert task_b["description"] == "Desc B"

        task_a = next(t for t in data if t["title"] == "Task A")
        assert task_a["description"] is None