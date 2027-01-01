# Development workflow

Create develop from main once foundation is accepted. Contributors branch from latest develop.

```bash
git switch develop
git pull origin develop
git switch -c feature/student-portal/profile
```

PR checklist:
- Assigned module only, unless shared change is agreed.
- UI, backend and database migration included.
- API contract/module README updated.
- Validation, RBAC and record ownership checked.
- Tests pass; screenshots and Postman evidence attached.
- No secrets or real personal data.
- Integration tested against current develop.

Suggested integration order: auth/identity + departments → student/alumni profiles → matching → batch selection/admin approval → sessions → career/resources → analytics.
