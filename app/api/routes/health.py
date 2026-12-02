"""Health check endpoint(s)."""

from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    """Return a basic health status."""
    return {"status": "ok"}