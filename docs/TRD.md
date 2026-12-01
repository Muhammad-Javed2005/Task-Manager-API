# Technical Requirements Document (TRD)
## Task Manager API

**Document status:** Draft for implementation  
**Version:** 1.0  
**Date:** 1 December 2026

---

## 1. Technical Overview

Build a synchronous REST API using Python and FastAPI. Persist data in SQLite. Use SQLAlchemy 2.x for database access, Pydantic models for request/response validation, and Pytest with FastAPI's test client for automated tests.

Keep the first version intentionally simple. Do not introduce asynchronous database access, Docker, authentication, migrations, or external services unless a documented technical need is identified and approved.

## 2. Technology Stack

| Area | Technology | Purpose |
|---|---|---|
| Language | Python 3.11+ | Application language |
| API framework | FastAPI | HTTP routes and OpenAPI docs |
| ASGI server | Uvicorn | Local development server |
| Validation | Pydantic v2 | Request and response schemas |
| ORM | SQLAlchemy 2.x | Database models and queries |
| Database | SQLite | Local persistent storage |
| Testing | Pytest | Automated tests |
| API test client | FastAPI TestClient / HTTPX | Endpoint tests |
| Version control | Git | History and checkpoints |

Use compatible stable versions and pin dependencies in the project's dependency file. The implementer must verify actual installed versions rather than assuming a version is available.

## 3. Runtime Requirements

- Python 3.11 or newer.
- A virtual environment for project dependencies.
- Application must run locally without internet access after dependencies are installed.
- SQLite database file must be stored in a predictable project data location or configured path.
- Tests must use an isolated temporary or in-memory database and must not modify a developer's real local database.

## 4. Application Configuration

Configuration should be centralized. At minimum support:
- Database URL/path.
- Application environment (development or test).
- Optional log level.

Use safe defaults for local development. Do not hard-code credentials or secrets. No secrets are required for this project.

The database location must be configurable so tests can use an isolated database.

## 5. API Requirements

Base path: `/api/v1`

| Method | Endpoint | Purpose | Success |
|---|---|---|---|
| `POST` | `/tasks` | Create a task | `201` |
| `GET` | `/tasks` | List tasks | `200` |
| `GET` | `/tasks/{task_id}` | Get one task | `200` |
| `PATCH` | `/tasks/{task_id}` | Partially update a task | `200` |
| `DELETE` | `/tasks/{task_id}` | Delete a task | `204` |
| `GET` | `/health` | Basic health check | `200` |

### 5.1 Create Task

Request example:

```json
{
  "title": "Read FastAPI documentation",
  "description": "Review routing and dependency injection"
}
```

Requirements:
- `title` is required, trimmed, non-empty, and at most 120 characters.
- `description` is optional and at most 1000 characters.
- `is_completed` is set to `false` by default and should not be client-controlled during creation unless the product owner approves otherwise.

### 5.2 List Tasks

- Return an array of task response objects.
- Return an empty array when no tasks exist.
- Use a deterministic ordering, newest first or oldest first; choose one, document it, and test it.
- Pagination is not required in version 1.

### 5.3 Get Task

- Return the task when the ID exists.
- Return `404` with a consistent error response when it does not.

### 5.4 Update Task

- Accept partial updates to `title`, `description`, and `is_completed`.
- Reject a request that contains no updatable fields.
- Apply the same validation limits as task creation.
- Update `updated_at` when a real change is applied.
- Return `404` for an unknown ID.

### 5.5 Delete Task

- Delete the task when it exists.
- Return `204` with no response body.
- Return `404` for an unknown ID.

## 6. Validation and Error Handling

- Use Pydantic schemas for request validation.
- Reject whitespace-only titles.
- Reject titles longer than 120 characters.
- Reject descriptions longer than 1000 characters.
- Reject invalid field types.
- Return consistent application-level error details for missing resources.
- Do not expose stack traces or internal database details in API responses.
- Let FastAPI handle standard request validation responses unless a deliberate, documented custom format is implemented.

## 7. Database Requirements

Use a single `tasks` table. Define a primary key and non-null constraints for required fields. Store completion as a boolean-compatible column. Store timestamps consistently in UTC.

Use SQLAlchemy sessions with clear lifecycle management. Ensure sessions are closed after each request. Avoid sharing a session across requests.

## 8. Testing Requirements

Use Pytest. At minimum test:
- Health endpoint.
- Create task with valid input.
- Create task with missing, empty, whitespace-only, and overlong title.
- Create task with overlong description.
- List empty and populated task collections.
- Retrieve existing and missing task.
- Update one field and multiple fields.
- Reject empty update payload.
- Update missing task.
- Toggle completion in both directions.
- Delete existing and missing task.
- Persistence behavior using a temporary file-backed database or equivalent reliable test.
- Response status codes and response shapes.

Tests must not rely on the developer's real database. Tests must be repeatable and isolated.

## 9. Logging

Use Python's standard logging facilities. Log useful operational events without logging sensitive or unnecessarily large request payloads. Do not add a complex observability stack.

## 10. Security Requirements

- Validate all client input.
- Do not expose internal exceptions or filesystem paths in API responses.
- Do not commit local database files, virtual environments, caches, or secrets.
- Bind the development server to localhost by default.
- Do not add authentication because single-user local use is an explicit version 1 constraint; document that this is not suitable for public deployment as-is.

## 11. Code Quality

- Use type hints for public functions.
- Keep route handlers small.
- Separate API schemas from database models.
- Keep database operations out of unrelated modules.
- Avoid unnecessary abstractions and premature optimization.
- Use clear naming and focused functions.

## 12. Definition of Done

A task is done only when:
1. Its implementation matches the approved requirement.
2. Relevant automated tests have actually run and passed.
3. Acceptance criteria are verified.
4. Independent code review is approved.
5. No unresolved Critical or High findings remain.
6. Progress files are updated.
7. A scoped Git checkpoint is created when appropriate and authorized.

A successful import or a code-generation response is not evidence that tests passed.
