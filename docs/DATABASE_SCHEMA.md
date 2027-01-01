# Shared database schema and ownership

This document is the coordination contract; module owners must submit a reviewed ERD and migration before creating cross-module foreign keys.

## Shared tables
- roles: id, code (unique), display_name.
- users: id (UUID), full_name, email (unique), password_hash, role_id, is_active, created_at, updated_at.
- departments: id (UUID), code (unique), name (unique), is_active.
- student_profiles: id, user_id (unique FK users), register_number (unique; restricted access), department_id, study_year, graduation_year (nullable).
- alumni_profiles: id, user_id (unique FK users), graduation_year, department_id, company, designation, industry.

## Module-owned table families
- Student Portal: student_skills, student_interests, career_preferences.
- Alumni Portal: alumni_expertise, alumni_preferences, alumni_availability.
- Matching: match_results, match_scores, matching_history.
- Batch: mentorship_batches, batch_members, batch_submissions.
- Admin: admin_profiles, batch_approvals, approval_history, audit_records.
- Sessions: sessions, attendance, session_reports.
- Career: resume_records, resume_analysis, career_recommendations, assistant_history.
- Resources: feedback, learning_resources, resource_categories.
- Progress: student_progress, milestones, progress_reports, analytics_records.

## Required constraints
- One canonical user per person; student/alumni/admin profile rows reference users.
- Student register number is unique and must be stored as text, never numeric/scientific notation.
- Department is a foreign key, not free text.
- Batch membership has unique(batch_id, student_id); enforce no duplicate active mentorship assignment transactionally.
- Batch capacity is validated on the server; default expected range is 4–5, with explicit policy configurable by admin.
- All important state transitions have actor, timestamp and reason.
- Use foreign keys, indexes and check constraints where appropriate. Prefer soft deactivation over deleting historical records.

## Migration discipline
One Alembic history for the shared database. Coordinate migration order and dependencies. Never edit an already-shared migration; add a corrective migration. Test upgrade and downgrade on a disposable database before merge.
