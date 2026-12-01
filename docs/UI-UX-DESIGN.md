# API Experience and Interaction Design
## Task Manager API

**Document status:** Draft for implementation  
**Version:** 1.0  
**Date:** 1 December 2026

---

## 1. Purpose

This project is a backend-only REST API. It does not include a graphical web or mobile interface. This document therefore defines the API consumer experience: endpoint naming, request and response conventions, error messages, and the interactive Swagger UI experience.

Do not build a frontend as part of version 1.

## 2. API Experience Principles

- Use predictable REST resource naming.
- Use standard HTTP methods and status codes.
- Keep request and response fields consistent.
- Make validation errors understandable.
- Return only the data a client needs.
- Provide automatically generated OpenAPI documentation.
- Avoid surprising behavior, hidden defaults, or inconsistent error formats.

## 3. API Navigation

Base path: `/api/v1`

| Resource / Action | Method | Path |
|---|---|---|
| Health check | GET | `/health` |
| Create task | POST | `/tasks` |
| List tasks | GET | `/tasks` |
| View task | GET | `/tasks/{task_id}` |
| Update task | PATCH | `/tasks/{task_id}` |
| Delete task | DELETE | `/tasks/{task_id}` |

FastAPI Swagger UI should be available at `/docs` in local development. OpenAPI JSON should be available at `/openapi.json`.

## 4. Task Representation

Example response:

```json
{
  "id": 1,
  "title": "Read FastAPI documentation",
  "description": "Review routing and dependency injection",
  "is_completed": false,
  "created_at": "2026-12-01T12:00:00Z",
  "updated_at": "2026-12-01T12:00:00Z"
}
```

The exact timestamp serialization may use an ISO 8601 UTC representation supported by the chosen implementation. Keep it consistent across all responses.

## 5. Create Task Interaction

**Request**

```http
POST /api/v1/tasks
Content-Type: application/json
```

```json
{
  "title": "Read FastAPI documentation",
  "description": "Review routing and dependency injection"
}
```

**Expected result**
- Status: `201 Created`
- Body: the newly created task, including generated ID and timestamps.

## 6. List and View Interactions

`GET /api/v1/tasks` returns an array. An empty collection returns `200 OK` with `[]`, not `404`.

`GET /api/v1/tasks/{task_id}` returns one task with `200 OK`. An unknown ID returns `404 Not Found`.

## 7. Update Interaction

**Request**

```http
PATCH /api/v1/tasks/1
Content-Type: application/json
```

```json
{
  "is_completed": true
}
```

Only supplied fields are changed. Omitted fields remain unchanged. An empty update object must be rejected with a clear validation response. An unknown task ID returns `404`.

## 8. Delete Interaction

`DELETE /api/v1/tasks/1` returns `204 No Content` when deletion succeeds. The response must not include a JSON body. An unknown ID returns `404`.

## 9. Validation Experience

The API must reject:
- Missing title on creation.
- Empty or whitespace-only title.
- Title longer than 120 characters.
- Description longer than 1000 characters.
- Invalid data types.
- Empty update payload.

Use FastAPI's standard `422` validation response unless a custom response format is approved and documented.

## 10. Error Response Expectations

For an unknown task, use a clear response such as:

```json
{
  "detail": "Task with id 123 was not found"
}
```

The precise wording may differ, but it must be consistent and must not expose stack traces, SQL statements, or internal filesystem paths.

## 11. API Documentation Experience

The Swagger UI should:
- Display the API title and version.
- Group endpoints under meaningful tags such as `Tasks` and `Health`.
- Show request schemas and response models.
- Make required fields and field limits visible.
- Include concise endpoint descriptions.

## 12. Accessibility and Frontend Scope

No custom frontend is included. Swagger UI is the primary interactive interface for this pilot. If a frontend is added in a future version, create a separate UI/UX specification and obtain approval before implementation.

## 13. Acceptance Checks

- Endpoint paths and methods match this document.
- Success status codes are consistent.
- Empty task list returns an empty array.
- Invalid inputs produce understandable validation responses.
- Missing resources produce `404`.
- Delete returns `204` with no body.
- Swagger UI accurately describes the API.
