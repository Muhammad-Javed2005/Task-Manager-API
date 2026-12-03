"""Tests for health endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_versioned_health() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_responses_identical() -> None:
    root = client.get("/health")
    versioned = client.get("/api/v1/health")
    assert root.status_code == versioned.status_code
    assert root.json() == versioned.json()