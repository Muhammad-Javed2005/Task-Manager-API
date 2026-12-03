"""FastAPI application factory and entrypoint."""

from fastapi import APIRouter, FastAPI

from app.api.routes import health, tasks

app = FastAPI(
    title="Task Manager API",
    version="0.1.0",
    description="Task Manager API - JADF Pilot",
)

# Root-level health endpoint (per TRD §5).
app.include_router(health.router)

# Versioned health endpoint under /api/v1 (per UI-UX-DESIGN §3 / D-011).
api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(tasks.router)
app.include_router(api_router)