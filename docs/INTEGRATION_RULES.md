# Shared integration rules

## Non-negotiable shared ownership
- Module 1 owns canonical authentication, user identity, role definitions, app routing shell and role-based navigation.
- Module 2 coordinates the canonical department reference list.
- Shared frontend infrastructure (app shell, router, AuthContext, Axios client, tokens and common UI) is maintained centrally. Module owners consume it; they do not fork or replace it.
- Shared backend infrastructure (config, extensions, auth decorators, error handlers, database base conventions and migration environment) is centrally maintained.
- One React application, one Flask application and one PostgreSQL database. Never create standalone module applications or separate database instances.

## Change process
1. Module owner opens an issue describing the shared change and affected modules.
2. Other affected owners review the proposed contract.
3. Shared maintainer creates a small PR with tests and migration impact.
4. Module owners update their code against the merged contract.
5. Integration owner validates all affected modules.

## File ownership
See MODULE_OWNERSHIP.md. Changes outside assigned folders require approval. Avoid simultaneous edits to shared files. Rebase/update branches before PR; resolve conflicts with the file owner, not by overwriting their work.

## Naming
- React components: PascalCase; hooks: useCamelCase.
- Python modules/functions: snake_case; classes: PascalCase.
- API paths: plural nouns, lowercase, kebab-free path segments where practical.
- Database tables: snake_case plural; columns: snake_case.
- Use UUID primary keys for cross-module entities.
