"""Test configuration and fixtures for isolated database testing."""

import os
import tempfile
from pathlib import Path
from typing import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings
from app.db.base import Base
from app.db.session import get_db
from app.main import app


# Create a temporary database file for each test function
@pytest.fixture(scope="function")
def test_db_path() -> Generator[str, None, None]:
    """Create a temporary SQLite database file for each test."""
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as tmp:
        db_path = tmp.name

    # Use file-backed SQLite for better connection handling in tests
    db_url = f"sqlite:///{db_path}"
    os.environ["DATABASE_URL"] = db_url

    # Create tables
    engine = create_engine(db_url, connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)

    yield db_path

    # Cleanup
    engine.dispose()
    if os.path.exists(db_path):
        os.unlink(db_path)
    os.environ.pop("DATABASE_URL", None)


@pytest.fixture(scope="function")
def test_db_session(test_db_path: str) -> Generator[Session, None, None]:
    """Create a new database session for each test function with clean database."""
    db_url = f"sqlite:///{test_db_path}"
    engine = create_engine(db_url, connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(
        bind=engine,
        autocommit=False,
        autoflush=False,
        class_=Session,
    )

    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()
        engine.dispose()


@pytest.fixture(scope="function")
def client(test_db_session: Session) -> Generator[TestClient, None, None]:
    """Create a TestClient with overridden database dependency."""

    def override_get_db() -> Generator[Session, None, None]:
        try:
            yield test_db_session
        finally:
            pass  # Session is managed by the test_db_session fixture

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def settings_override(test_db_path: str) -> Generator[Settings, None, None]:
    """Override settings for tests with test database URL."""
    original_database_url = os.environ.get("DATABASE_URL")
    os.environ["DATABASE_URL"] = f"sqlite:///{test_db_path}"
    os.environ["ENVIRONMENT"] = "test"

    # Create new settings instance with test config
    test_settings = Settings()

    yield test_settings

    # Restore original environment
    if original_database_url:
        os.environ["DATABASE_URL"] = original_database_url
    else:
        os.environ.pop("DATABASE_URL", None)
    os.environ.pop("ENVIRONMENT", None)