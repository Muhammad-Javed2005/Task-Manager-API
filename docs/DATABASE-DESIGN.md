# Database Design Document
## Task Manager API

**Document status:** Draft for implementation  
**Version:** 1.0  
**Date:** 1 December 2026

---

## 1. Database Overview

Version 1 uses SQLite with SQLAlchemy 2.x. The database contains one application table, `tasks`. There are no users or relationships because multi-user support and authentication are explicitly out of scope.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    TASKS {
        INTEGER id PK
        VARCHAR_120 title
        VARCHAR_1000 description
        BOOLEAN is_completed
        DATETIME created_at
        DATETIME updated_at
    }
```

## 3. Table: `tasks`

| Column | Suggested Type | Constraints | Description |
|---|---|---|---|
| `id` | INTEGER | Primary key, auto-generated | Unique task identifier |
| `title` | VARCHAR(120) | NOT NULL | Task title |
| `description` | VARCHAR(1000) | NULL allowed | Optional details |
| `is_completed` | BOOLEAN | NOT NULL, default false | Completion state |
| `created_at` | DATETIME | NOT NULL | Creation timestamp in UTC |
| `updated_at` | DATETIME | NOT NULL | Last update timestamp in UTC |

SQLite does not enforce all declared VARCHAR lengths in the same way as some database engines. Enforce the 120- and 1000-character limits at the application validation layer and add database constraints only where appropriate.

## 4. Keys and Relationships

- `id` is the primary key.
- No foreign keys are required in version 1.
- No join tables are required.
- Do not add a users table unless multi-user functionality is approved.

## 5. Data Integrity Rules

1. Every task must have a unique generated ID.
2. Title must not be null or blank.
3. Title must not exceed 120 characters.
4. Description may be null but must not exceed 1000 characters.
5. Completion status must be boolean.
6. Both timestamps must be populated.
7. Timestamps must be stored and interpreted consistently as UTC.
8. `updated_at` must change when task data is modified.

## 6. Timestamp Strategy

Use timezone-aware UTC timestamps at the application boundary. SQLite's datetime storage behavior must be handled consistently by the SQLAlchemy model and serialization layer. Tests must verify the chosen behavior.

## 7. Indexing

No additional indexes are required for the first version. The primary key index is sufficient for the expected small local dataset. Add indexes only if a measured query requirement justifies them.

## 8. Database Session Lifecycle

- Create the SQLAlchemy engine from centralized configuration.
- Create a session factory.
- Provide a request-scoped session dependency.
- Ensure each request's session is closed after use.
- Roll back failed transactions where necessary.
- Use a separate test database for automated tests.

## 9. Initialization and Schema Changes

For this small pilot, the initial schema may be created through SQLAlchemy metadata during application startup or a deliberate initialization function. Keep initialization predictable and testable.

If schema migrations become necessary, propose and document a migration tool before introducing it. Do not silently change a schema after data has been created.

## 10. Test Data and Isolation

- Tests must not connect to the developer's normal local database.
- Use a temporary database or isolated in-memory database.
- Create and clean test schema safely within test fixtures.
- Include tests for persistence across application/database connections where relevant.
- Never use real user data in tests.

## 11. Backup and Data Handling

This is a local learning project and does not require an automated backup service. The SQLite database file is runtime data and should normally be excluded from Git. Do not delete an existing database as part of setup or testing.

## 12. Future Extensions (Not Version 1)

Potential future changes, requiring separate approval and design:
- `users` table and task ownership.
- Foreign key from tasks to users.
- Categories or tags.
- Due dates and reminders.
- Soft deletion or task history.

## 13. Database Acceptance Checks

- SQLAlchemy model matches the documented fields.
- Primary key is generated correctly.
- Required and optional fields behave as specified.
- Input limits are enforced.
- UTC timestamps are consistent.
- Database sessions are closed reliably.
- Tests use isolated database state.
- Local database files are not accidentally committed.
