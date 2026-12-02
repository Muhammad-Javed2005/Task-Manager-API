# DECISIONS.md
## Task Manager API – JADF Pilot

Record significant architectural and technical decisions with their reasoning.

### D-001: Project Root Directory
- **Decision:** Use existing `D:\REST API` as project root.
- **Reason:** Preserve existing Git history, user files, and repository setup. No new project folder needed.
- **Date:** 1 December 2026

### D-002: Database URL Format
- **Decision:** Use SQLite URL format `sqlite:///./data/tasks.db` as default for `DATABASE_URL`.
- **Reason:** Standard SQLAlchemy connection string format; configurable via environment variable for test isolation.
- **Date:** 1 December 2026

### D-003: Dependency Management
- **Decision:** Use `uv` and `pyproject.toml` exclusively. No `requirements.txt`.
- **Reason:** Project already initialized with `uv`; avoids duplicate dependency configuration.
- **Date:** 1 December 2026

### D-004: Synchronous SQLAlchemy
- **Decision:** Use synchronous SQLAlchemy 2.x (not async).
- **Reason:** Per TRD §3 and ARCHITECTURE §9; simpler for small pilot project.
- **Date:** 1 December 2026

### D-005: Pydantic Version
- **Decision:** Use Pydantic v2.
- **Reason:** Per TRD §2 technology stack.
- **Date:** 1 December 2026

### D-006: Test Client
- **Decision:** Use FastAPI TestClient (HTTPX-based).
- **Reason:** Per TRD §8 and ARCHITECTURE §8.
- **Date:** 1 December 2026

### D-007: UTC Timestamps
- **Decision:** Store timezone-aware UTC timestamps at application boundary.
- **Reason:** Per DATABASE-DESIGN §6; ensures consistency across serialization.
- **Date:** 1 December 2026

### D-008: Task List Ordering
- **Decision:** Newest first (by `created_at` desc, then `id` desc).
- **Reason:** Deterministic ordering required by TRD §5.2; newest-first is intuitive for task lists.
- **Date:** 1 December 2026

### D-009: Empty Task List Response
- **Decision:** Return `200 OK` with `[]` for empty list (not 404).
- **Reason:** Per UI-UX-DESIGN §6; empty collection is a valid result.
- **Date:** 1 December 2026

### D-010: Empty PATCH Body
- **Decision:** Reject empty PATCH body with `422`.
- **Reason:** Per TRD §5.4 and UI-UX-DESIGN §7; an update must contain at least one field.
- **Date:** 1 December 2026

### D-011: Health Endpoint
- **Decision:** Expose both `/health` and `/api/v1/health` with identical responses.
- **Reason:** TRD §5 lists `/health`; UI-UX-DESIGN §3 lists health under base path `/api/v1`. Both paths supported for consistency and discoverability.
- **Date:** 1 December 2026