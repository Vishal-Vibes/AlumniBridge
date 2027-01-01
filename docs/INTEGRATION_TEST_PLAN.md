# Integration test plan

## Critical end-to-end workflows
1. Student registers, signs in and completes a student profile.
2. Alumni registers/signs in and completes expertise, preferences and availability.
3. Matching produces ranked recommendations with scores and explanations, without creating assignments.
4. Alumni selects students and submits a proposed batch.
5. Faculty/HOD approves, rejects or requests changes; audit history records the decision.
6. Approved batch mentor schedules a session; members record attendance and session report.
7. Student submits session feedback; authorized mentor/admin can view permitted aggregate feedback.
8. Student uploads a valid synthetic PDF resume and receives analysis; invalid/oversized files are rejected.
9. Student tracks milestones; faculty sees aggregate analytics without unauthorized student-level disclosure.

## Test categories
- Unit: scoring, validation, state transitions and calculations.
- API: auth, RBAC, ownership, status codes and error envelopes.
- Database: constraints, transactions, migration upgrade/downgrade and duplicate prevention.
- UI: form validation, loading/empty/error states, responsive layout and keyboard navigation.
- Integration: API + PostgreSQL + React workflow.

## Release gate
No module is complete until its tests pass, its migration is reviewed, API docs are current, and its PR has evidence. Use synthetic fixtures only.
