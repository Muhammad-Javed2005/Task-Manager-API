# Implementation Plan
## Task Manager API – JADF Pilot

**Document status:** Proposed plan; task execution requires orchestrator review  
**Version:** 1.0  
**Date:** 1 December 2026

---

## 1. Purpose

This document breaks the approved product and technical requirements into small, verifiable implementation tasks. Claude Code acting as the JADF orchestrator should review this plan, confirm dependencies, prepare test cases, delegate implementation, execute tests, obtain independent review, and update persistent progress files.

Do not implement the entire project in one large operation.

## 2. Execution Rules

1. Read all six documents before implementation.
2. Identify conflicts, missing requirements, and ambiguous decisions.
3. Present a concise analysis and proposed task breakdown.
4. Do not start implementation until the user approves the plan.
5. Execute one task at a time.
6. Use the appropriate global agents and skills; do not require the user to invoke every agent manually.
7. Tester prepares relevant test cases before implementation.
8. Developer implements only the approved task scope.
9. Execute tests and inspect real output and exit status.
10. Code Reviewer independently reviews the implementation and evidence.
11. Bug Fixer addresses actionable failures or findings.
12. Re-run affected tests and regression tests after fixes.
13. Mark a task `COMPLETED` only after all required quality gates pass.
14. Update progress files and create a scoped Git checkpoint when appropriate.
15. Do not push to a remote repository without explicit user approval.

## 3. Proposed Project Phases and Tasks

### Phase 0 – Project Inspection and Planning

| Task ID | Task | Expected Output | Dependencies |
|---|---|---|---|
| PLAN-001 | Read and analyze all six documents | Requirements analysis and ambiguity list | None |
| PLAN-002 | Validate task breakdown and dependencies | Approved task backlog | PLAN-001 |
| PLAN-003 | Inspect environment and initialize project safely | Environment report and approved project scaffold | PLAN-002 |

**Quality gate:** User approves the task breakdown and any material technical decisions.

### Phase 1 – Application Foundation

| Task ID | Task | Expected Output | Dependencies |
|---|---|---|---|
| TASK-001 | Create Python project configuration and `.gitignore` | Reproducible project setup | PLAN-003 |
| TASK-002 | Create FastAPI application and health endpoint | Running application and health route | TASK-001 |
| TASK-003 | Configure SQLite engine, session factory, and base model | Testable database foundation | TASK-001 |

**Quality gate:** Application starts; health test passes; database connection/session tests pass.

### Phase 2 – Task Data and API

| Task ID | Task | Expected Output | Dependencies |
|---|---|---|---|
| TASK-004 | Create task ORM model and Pydantic schemas | Validated task data model | TASK-003 |
| TASK-005 | Implement task creation and listing | POST and GET collection endpoints | TASK-004 |
| TASK-006 | Implement task retrieval by ID | GET detail endpoint and 404 behavior | TASK-005 |
| TASK-007 | Implement partial task updates | PATCH endpoint and validation | TASK-006 |
| TASK-008 | Implement task deletion | DELETE endpoint and 204/404 behavior | TASK-007 |

**Quality gate:** Each endpoint has positive, negative, and relevant edge-case tests.

### Phase 3 – Verification and Hardening

| Task ID | Task | Expected Output | Dependencies |
|---|---|---|---|
| TASK-009 | Complete integration and persistence tests | Reliable test coverage | TASK-008 |
| TASK-010 | Run full test suite and quality checks | Test and quality report | TASK-009 |
| TASK-011 | Conduct independent code review | Review report and decision | TASK-010 |
| TASK-012 | Resolve findings and re-verify | Verified fixes and approved review | TASK-011 |

**Quality gate:** All required tests pass; acceptance criteria are verified; no unresolved Critical or High findings remain.

### Phase 4 – Documentation and Handover

| Task ID | Task | Expected Output | Dependencies |
|---|---|---|---|
| TASK-013 | Write setup and usage README | Reproducible developer instructions | TASK-012 |
| TASK-014 | Verify clean setup and final acceptance criteria | Final verification report | TASK-013 |
| TASK-015 | Prepare local Git history and handover | Clean, documented local repository state | TASK-014 |

**Quality gate:** Another developer can install, run, test, and use the API from the documentation.

## 4. Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Main Claude Code orchestrator | Understand requirements, select tasks, coordinate agents, enforce gates, update state |
| Tester | Design test cases before implementation and verify behavior with actual tests |
| Developer | Implement the approved task within scope |
| Code Reviewer | Independently review code, requirements, security, maintainability, and test evidence |
| Bug Fixer | Diagnose root causes and implement focused corrections when required |

Use the global skills where relevant:
- `project-init`
- `execute-task`
- `test-and-verify`
- `review-code`
- `fix-issues`
- `save-progress`
- `resume-project`

## 5. Quality Gate

A task may be marked `COMPLETED` only when:
- Implementation is present and matches the task scope.
- Required tests have actually executed and passed.
- Relevant acceptance criteria are verified.
- Independent review is approved where required.
- No unresolved Critical or High severity findings remain.
- Progress tracking is updated.
- A suitable Git checkpoint is created when authorized and appropriate.

If a required condition fails, keep the task incomplete or mark it `BLOCKED`. Never invent test results or review approval.

## 6. Progress Persistence

Create and maintain these project-level files during implementation:

```text
CURRENT-STATE.md
TASK-STATUS.md
NEXT-ACTION.md
DECISIONS.md
ISSUES.md
```

Maintain `TEST-REPORT.md` and `REVIEW-REPORT.md` when meaningful test/review cycles occur. Record actual results, evidence summaries, timestamps, and unresolved work.

## 7. Git Strategy

- Initialize a local Git repository after inspecting the directory and confirming it is safe.
- Create `.gitignore` before staging application files.
- Use meaningful commits for completed logical tasks or milestones, not one commit per file.
- Inspect `git status` and the full diff before every commit.
- Stage only files belonging to the intended task.
- Never commit `.env`, credentials, tokens, local database files, or unrelated user work.
- Do not use destructive Git cleanup commands to discard user changes.
- Ask the user before adding a remote or pushing to GitHub.

## 8. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Scope expands beyond a small API | Enforce the explicit out-of-scope list |
| Tests use the developer's database | Use an isolated test database |
| SQLite timestamp behavior differs from expectations | Define UTC behavior and test serialization |
| Agent claims tests passed without running them | Require actual command output and exit status |
| Reviewer misses a defect | Review actual diff and acceptance criteria independently |
| User changes are accidentally committed | Inspect status/diff and stage only scoped files |
| Session ends mid-task | Persist state and next action; resume by inspecting actual files and Git |

## 9. Completion Deliverables

At project completion, provide:
- Working FastAPI source code.
- SQLite persistence.
- Automated test suite and actual test results.
- API documentation through Swagger UI.
- README with setup, run, test, and endpoint instructions.
- Updated progress and decision records.
- Test and review reports.
- Local Git history with meaningful commits.
- Final acceptance report listing verified criteria and any known limitations.

## 10. Approval Required

This plan is proposed, not pre-approved execution authorization. The orchestrator must first read and reconcile all six documents, report ambiguities or conflicts, and ask the user to approve the final task breakdown before making implementation changes.
