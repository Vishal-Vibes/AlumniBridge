# API contract

Base path: `/api/v1`. JSON bodies. Protected endpoints use `Authorization: Bearer <access-token>`.

Error envelope:
```json
{ "error": { "code": "VALIDATION_ERROR", "message": "Please check the submitted fields", "details": {} } }
```

Rules: appropriate HTTP methods/status codes; server-side validation; derive identity from verified JWT, never trust browser-supplied role/user IDs; enforce role and record ownership; paginate collections with page/per_page; document request, response and failure cases.

Foundation endpoints:
- GET /health
- POST /auth/register
- POST /auth/login
- GET /auth/me
- Logout currently clears the client token; server-side JWT revocation is not yet implemented.

Each module adds and documents its endpoints in its module README.
