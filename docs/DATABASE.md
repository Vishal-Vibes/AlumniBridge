# Database conventions

Use PostgreSQL, SQLAlchemy ORM and Flask-Migrate/Alembic. Configure DATABASE_URL in untracked .env.

- One canonical users table; student/alumni/admin profile tables reference users.id one-to-one.
- Do not duplicate users, departments or role tables.
- Use UUID primary keys for domain entities; never use email as a foreign key.
- Add foreign keys, unique constraints, indexes, explicit delete behavior and created_at/updated_at as appropriate.
- Store timestamps in UTC.
- Use migrations for schema changes; do not rely on create_all() in production.
- Module owners own their tables but must document cross-module relationships and obtain review for shared identity/department changes.
- Commit only synthetic, repeatable development seed data.
