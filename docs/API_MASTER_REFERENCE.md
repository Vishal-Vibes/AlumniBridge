# Master API reference

Base URL: `/api/v1`. JSON. Authenticated requests send `Authorization: Bearer <access-token>`.

## Shared response conventions
Success: `{"success":true,"data":{},"message":"..."}`
Error: `{"success":false,"error":{"code":"VALIDATION_ERROR","message":"...","details":{}}}`

Use consistent status codes: 200 read/update, 201 create, 204 delete/no body, 400 malformed/validation, 401 unauthenticated, 403 forbidden, 404 not found, 409 conflict, 422 semantic validation where appropriate, 500 unexpected server failure. Do not expose stack traces or secrets.

## Foundation endpoints
- POST /auth/register — public student/alumni registration only.
- POST /auth/login — access token.
- GET /auth/me — authenticated current user.
- POST /auth/logout — client clears token; true server revocation requires a persistent JWT blocklist and is not yet implemented.
- GET /health — service status.

## Planned module endpoint namespaces
- /students
- /alumni
- /matching/recommendations
- /batches and /batches/{id}/submit
- /admin/batches/{id}/decision
- /sessions and /sessions/{id}/attendance
- /career/guidance and /resumes
- /feedback and /resources
- /progress and /analytics

These are namespace reservations, not claims that the endpoints are implemented. Each module must add exact methods, payloads, response examples, role requirements and errors here before integration.

## Rules
- JWT identity is authoritative; ignore browser-supplied actor IDs/roles.
- Enforce role and record ownership on the server.
- Paginate collection endpoints with page/per_page.
- Use ISO-8601 UTC timestamps.
- Never return password hashes, private resume storage paths or sensitive fields unnecessarily.
