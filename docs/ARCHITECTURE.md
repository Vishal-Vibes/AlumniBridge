# Architecture

One React SPA, one Flask API and one PostgreSQL database. Modules are feature areas, not separate applications.

Request flow: React route → shared Axios client → Flask module blueprint → service/business rules → SQLAlchemy → PostgreSQL.

- `app/core`: configuration, extensions, auth and shared utilities.
- `app/modules/<module>`: module routes, schemas, services and models.
- Canonical User/Role identity is owned by Module 1. Student, alumni and admin profiles reference that identity; never create duplicate login tables.
- REST JSON API under `/api/v1`; use UUID identifiers for domain entities, UTC timestamps, server-side RBAC and ownership checks.
- Matching is advisory only; it never creates assignments. Faculty/HOD approval is required before proposed batches become active.
