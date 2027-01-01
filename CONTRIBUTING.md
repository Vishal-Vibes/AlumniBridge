# Contributing

- `main` is stable; `develop` is the integration branch.
- Create `feature/<module>/<short-task>` from latest develop.
- Work only in your assigned `frontend/src/modules/<slug>`, `backend/app/modules/<slug>`, tests and docs. Shared files require prior team agreement.
- Module definition of done: Figma, responsive React UI, Flask API, SQLAlchemy models + migration, Axios integration, server validation, RBAC/ownership checks, tests, API docs, screenshots and PR review.
- PR target: `develop`. Include purpose, screenshots, endpoints, migrations, test evidence and limitations.
- Never commit .env, credentials, API keys, real student/alumni data, resume files or production exports. Use synthetic fixtures.
