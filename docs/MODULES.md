# Ten-module ownership map

Every owner completes their module end-to-end: Figma, React, Flask, PostgreSQL models/migrations, APIs, validation, tests and documentation.

| # | Module | Frontend folder | Backend folder |
|---|---|---|---|
| 1 | Homepage & Authentication | home-auth | home_auth |
| 2 | Student Portal | student-portal | student_portal |
| 3 | Alumni Mentor Portal | alumni-portal | alumni_portal |
| 4 | AI Mentor Matching | mentor-matching | mentor_matching |
| 5 | Alumni Selection & Batch Creation | batch-management | batch_management |
| 6 | Faculty/HOD Admin Dashboard | admin-dashboard | admin_dashboard |
| 7 | Mentorship Session Management | session-management | session_management |
| 8 | AI Career Guidance & Resume Analyzer | career-guidance | career_guidance |
| 9 | Feedback & Learning Resource Management | feedback-resources | feedback_resources |
| 10 | Progress Tracking & Analytics | progress-analytics | progress_analytics |

## Module acceptance criteria
1. Homepage/auth: public home, register/login/logout, JWT lifecycle, role redirects; owns canonical User and Role identity. Public registration must not create admin accounts.
2. Student portal: student profile, department dropdown, year, academic info, skills, interests, career goals and dashboard. Profile references canonical User.
3. Alumni portal: alumni profile, graduation year, department, employer, designation, expertise, mentoring preferences, capacity and availability.
4. Matching: initial configurable weights—interest 35%, skills/expertise 25%, career alignment 20%, education/research 10%, availability 10%. Persist scores/history and explain recommendations; no automatic assignment.
5. Batch management: alumni reviews recommendations, selects normally 4–5 students, submits proposed batch. Enforce capacity and prevent duplicate active assignments on server.
6. Admin: protected overview, batch approve/reject/request changes, student/alumni management and auditable decisions.
7. Sessions: scheduling, topic/mode, attendance, reports/history; check mentor and batch permissions.
8. Career/resume: guidance, PDF extraction, skill gaps and suggestions. Validate upload type/size and do not send resumes to third-party services without approval/consent.
9. Feedback/resources: session ratings, resource categories, authorized uploads, search/access; validate files and permissions.
10. Progress/analytics: milestones, participation, reports and aggregated faculty analytics; protect student-level data.

## Shared contracts to agree before migrations
Canonical User, Role and Department IDs; profile-to-user links; batch lifecycle/approval states; session/attendance identifiers; API error envelope, pagination and timestamps. Module owners must coordinate changes to shared tables.
