# Software Architecture Document
## Task Manager API

**Document status:** Draft for implementation  
**Version:** 1.0  
**Date:** 1 December 2026

---

## 1. Architecture Summary

Use a small layered architecture:

1. **API layer:** receives HTTP requests, validates inputs, invokes application operations, and returns HTTP responses.
2. **Schema layer:** defines Pydantic request and response models.
3. **Service layer:** contains task-related application logic.
4. **Data-access layer:** performs database operations using SQLAlchemy.
5. **Database layer:** stores task records in SQLite.
6. **Configuration layer:** provides application and database settings.

The architecture should be easy to understand and test. Do not add a message broker, microservices, repository framework, or dependency injection container beyond FastAPI's normal mechanisms.

## 2. High-Level Component Diagram

```mermaid
flowchart TD
    Client[API Client / Swagger UI] --> Routes[FastAPI Routes]
    Routes --> Schemas[Pydantic Schemas]
    Routes --> Service[Task Service]
    Service --> DataAccess[SQLAlchemy Data Access]
    DataAccess --> DB[(SQLite Database)]
    Config[Application Configuration] --> Routes
    Config --> DataAccess
```

## 3. Suggested Project Structure

```text
JADF-Pilot-Task-Manager/
├── docs/
│   ├── PRD.md
│   ├── TRD.md
│   ├── ARCHITECTURE.md
│   ├── UI-UX-DESIGN.md
│   ├── DATABASE-DESIGN.md
│   └── IMPLEMENTATION-PLAN.md
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── health.py
│   │       └── tasks.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py
│   └── db/
│       ├── __init__.py
│       ├── base.py
│       ├── session.py
│       └── models/
│           ├── __init__.py
│           └── task.py
├── tests/
│   ├── conftest.py
│   ├── test_health.py
│   └── test_tasks.py
├── .gitignore
├── README.md
├── requirements.txt
└── CLAUDE.md
```

This is a proposed structure, not permission to create every file immediately. The implementation plan controls sequencing. The developer may propose a small structural adjustment if technically justified; record approved changes in `DECISIONS.md`.

## 4. Component Responsibilities

### 4.1 `app/main.py`
- Create the FastAPI application.
- Register API routers.
- Set title, version, and description.
- Configure only necessary application-level behavior.

### 4.2 `app/core/config.py`
- Centralize settings and environment configuration.
- Provide a configurable database URL.
- Avoid secrets and unnecessary configuration complexity.

### 4.3 `app/api/routes/`
- Define HTTP endpoints and status codes.
- Parse path and request data.
- Use dependency injection to obtain a database session where appropriate.
- Delegate business logic to the service layer.

### 4.4 `app/schemas/`
- Define create, update, and response schemas.
- Enforce field length and non-empty title validation.
- Ensure response models do not expose internal ORM details.

### 4.5 `app/services/`
- Implement task use cases.
- Coordinate data access and not-found behavior.
- Avoid HTTP-specific concerns where practical.

### 4.6 `app/db/`
- Define SQLAlchemy engine, session lifecycle, declarative base, and ORM model.
- Keep database setup isolated so tests can override it.

### 4.7 `tests/`
- Keep tests independent of the developer's local database.
- Cover endpoint behavior, validation, persistence, and error cases.

## 5. Request Lifecycle

For a typical request:

1. Client sends an HTTP request.
2. FastAPI matches the route and validates path/body data.
3. A request-scoped database session is provided.
4. The route calls the relevant task service operation.
5. The service uses the database model/data-access functionality.
6. The result is converted to a response schema.
7. FastAPI returns the documented status code and response body.
8. The request-scoped session is closed.

## 6. Dependency Direction

Expected dependency direction:

`API routes → schemas and services → database access/models`

Configuration may be consumed by application and database setup. Database modules must not import API route modules. Avoid circular imports.

## 7. Error Handling Strategy

- Validation errors: handled by FastAPI/Pydantic, normally `422`.
- Missing task: application-level `404`.
- Unexpected internal error: generic server response; detailed exception may be logged locally without exposing internals to clients.
- Database session cleanup must occur even when an exception is raised.

## 8. Testing Architecture

Use FastAPI's dependency override mechanism to supply an isolated test database session. Use a temporary SQLite database or in-memory database with correct connection handling. Tests should be deterministic and must not use production data.

## 9. Architecture Constraints

- Monolith, not microservices.
- Synchronous SQLAlchemy for simplicity.
- No authentication in version 1.
- No frontend.
- No external network dependency at runtime.
- No premature optimization.

## 10. Architecture Decision Records

Record decisions that materially affect architecture in `DECISIONS.md`, including:
- Choice of SQLite and SQLAlchemy.
- Layer boundaries.
- Timestamp storage convention.
- Task list ordering.
- Any approved deviation from the proposed structure.

## 11. Architecture Acceptance Checks

- Responsibilities are separated clearly.
- API modules do not contain direct, repeated database logic.
- Database sessions have a clear lifecycle.
- Tests can override the database dependency.
- No circular imports.
- The architecture remains proportionate to the small project scope.
