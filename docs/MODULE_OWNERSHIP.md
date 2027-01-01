# Module ownership and shared file boundaries

| Module | Frontend ownership | Backend ownership | Shared dependencies |
|---|---|---|---|
| 1 Homepage/Auth | modules/home-auth | modules/home_auth | app shell, auth, User, Role |
| 2 Student Portal | modules/student-portal | modules/student_portal | User, Department |
| 3 Alumni Portal | modules/alumni-portal | modules/alumni_portal | User, Department |
| 4 Mentor Matching | modules/mentor-matching | modules/mentor_matching | Student/Alumni profiles |
| 5 Batch Management | modules/batch-management | modules/batch_management | Match, Student, Alumni |
| 6 Admin Dashboard | modules/admin-dashboard | modules/admin_dashboard | RBAC, batches, audit |
| 7 Sessions | modules/session-management | modules/session_management | Batch, mentor, members |
| 8 Career/Resume | modules/career-guidance | modules/career_guidance | User, file storage |
| 9 Feedback/Resources | modules/feedback-resources | modules/feedback_resources | Sessions, file storage |
| 10 Progress/Analytics | modules/progress-analytics | modules/progress_analytics | Sessions, feedback, milestones |

## Shared paths — no unilateral edits
- frontend/src/app/**
- frontend/src/components/**
- frontend/src/context/**
- frontend/src/lib/**
- frontend/src/styles/**
- backend/app/core/**
- backend/app/__init__.py
- backend/migrations/** (coordinate all migrations)
- docs/API_MASTER_REFERENCE.md
- docs/DATABASE_SCHEMA.md

## Module PR requirements
A PR must state owned paths, shared paths touched, dependent modules, migration impact, tests run and reviewer(s). Keep module work isolated. Never use force-push to erase another contributor's commits.
