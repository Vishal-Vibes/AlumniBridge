# Homepage & Authentication — frontend ownership

Public homepage, registration/login, JWT lifecycle, logout behavior and role-based route access. Owns canonical User/Role identity; public registration may create student/alumni only.

## Required implementation
- Responsive, accessible React pages and reusable module-local components.
- Loading, empty, success and error states; client-side UX validation backed by server validation.
- Use shared Axios client from `../../lib/api.js` (adjust relative import as needed) and shared design tokens. Do not create a separate app or API client.
- Coordinate shared routing/navigation changes before editing app shell.
- Add component/integration tests and document routes, screenshots and API usage.

Backend contract, database and acceptance checklist: see `docs/MODULES.md` at repository root.