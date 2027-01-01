# Feedback & Learning Resource Management — backend ownership

Feedback, ratings, resource categories, upload/search/access endpoints and file authorization.

## Required implementation
- Add a module blueprint and register it through the shared application factory after coordinating the route prefix.
- Add SQLAlchemy models, constraints, relationships and a committed Flask-Migrate migration.
- Keep request validation, business logic and persistence separated (schemas/validators, services, models).
- Enforce JWT authentication, role authorization and record ownership server-side.
- Add API tests with synthetic fixtures; document endpoints, request/response examples and failure cases.
- Do not create a duplicate User, Role or Department table. Coordinate cross-module foreign keys before migration.

See root `docs/MODULES.md`, `docs/API_CONTRACT.md` and `docs/DATABASE.md`.