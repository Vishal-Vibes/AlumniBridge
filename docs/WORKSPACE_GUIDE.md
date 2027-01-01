# AlumniBridge — Ten-Module Workspace Guide

> Coordination baseline for independent module teams. This document is for implementation planning and repository hygiene; it does not authorize use of real student/alumni data.

## 1. Working principles
- Each module owns its own frontend, backend and database implementation.
- Shared contracts are agreed before integration; do not edit another module's files without its owner's review.
- Use synthetic fixtures only while repository access and data approvals are unresolved.
- Keep secrets, personal records, contact details and production exports out of Git.
- Work on feature branches and open pull requests. Do not push directly to `main` or `develop`.

## 2. Ten-module ownership map
The repository must not invent module names or owners. The project coordinator fills these in after the official allocation is confirmed.

| Module | Team / owner | Frontend area | Backend area | Database area | Status |
|---|---|---|---|---|---|
| M01 | TBD | `modules/m01/frontend/` | `modules/m01/backend/` | `modules/m01/database/` | Planned |
| M02 | TBD | `modules/m02/frontend/` | `modules/m02/backend/` | `modules/m02/database/` | Planned |
| M03 | TBD | `modules/m03/frontend/` | `modules/m03/backend/` | `modules/m03/database/` | Planned |
| M04 | TBD | `modules/m04/frontend/` | `modules/m04/backend/` | `modules/m04/database/` | Planned |
| M05 | TBD | `modules/m05/frontend/` | `modules/m05/backend/` | `modules/m05/database/` | Planned |
| M06 | TBD | `modules/m06/frontend/` | `modules/m06/backend/` | `modules/m06/database/` | Planned |
| M07 | TBD | `modules/m07/frontend/` | `modules/m07/backend/` | `modules/m07/database/` | Planned |
| M08 | TBD | `modules/m08/frontend/` | `modules/m08/backend/` | `modules/m08/database/` | Planned |
| M09 | TBD | `modules/m09/frontend/` | `modules/m09/backend/` | `modules/m09/database/` | Planned |
| M10 | TBD | `modules/m10/frontend/` | `modules/m10/backend/` | `modules/m10/database/` | Planned |

## 3. Folder and file ownership
Each module may create and maintain files only within its own `modules/mXX/` directory. Shared files are maintained by the integration coordinator:
- `shared/contracts/` — API and event contracts
- `shared/design-system/` — tokens and reusable UI conventions
- `shared/database/` — cross-module schema decisions and migration coordination
- `docs/` — project-wide documentation

If an existing repository layout differs, map these boundaries in the module README before moving or renaming anything.

## 4. API contract checklist
For every endpoint, document:
- method and path;
- authentication and role required;
- request schema and validation;
- success and error response examples;
- pagination/filtering where relevant;
- data owner and source of truth;
- audit and privacy considerations.

Use versioned routes (for example, `/api/v1/...`). Do not duplicate another module's business logic.

## 5. Database coordination
- A module owns its tables and migrations within its declared namespace.
- Prefix or schema-qualify tables to avoid collisions (for example, `m03_...` where the DB platform requires it).
- Never edit another module's migration.
- Shared foreign keys and cross-module joins require an agreed contract and review.
- Use migrations; do not rely on manual production schema edits.
- Seed only fabricated records.

## 6. Design system
Provisional palette pending the reference video and final palette from the project coordinator:
- Primary burgundy: `#981818`
- Dark burgundy: `#881818`
- Main background: `#F8F8F8`
- Warm background: `#F8F8E8`
- Light red surface: `#F8E8E8`
- Main text: `#080808`
- Accent: muted gold/yellow (exact token TBD)

Do not treat these provisional values as final until the supplied reference is reviewed. Use semantic tokens rather than hard-coded colors. Keep typography hierarchy consistent: page title, section title, card title, body, helper text and metadata. Ensure readable contrast, responsive spacing, keyboard focus and mobile layouts.

## 7. Pull request checklist
- [ ] Only files within the assigned module or approved shared area changed.
- [ ] No secrets or real personal data.
- [ ] API and DB changes documented.
- [ ] Tests added or updated.
- [ ] Build/lint/test results included.
- [ ] Screenshots for visible UI changes.
- [ ] Reviewer from the owning module requested.
- [ ] Integration impact and rollback notes included.

## 8. Current restriction
Real-data import, production database connection, external messaging and any access requiring private repository visibility are postponed until the repository owner is available and privacy/access approval is verified. Continue with documentation, synthetic data, local development and safe automated checks only.
