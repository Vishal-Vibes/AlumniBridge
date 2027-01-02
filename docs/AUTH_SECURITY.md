# Authentication security baseline

## Public account creation
- Public registration supports only the `student` and `alumni` roles.
- Privileged roles (faculty, HOD, administrator) must be provisioned through a separately authorized administrative process; they are never accepted from public registration.
- Names are trimmed and length-limited. Email addresses are normalized and validated before persistence.
- Passwords are stored as Werkzeug password hashes; plaintext passwords must never be logged or returned.
- Duplicate email conflicts return HTTP 409, including database uniqueness races.

## Login and identity
- Login returns the same generic invalid-credentials response for unknown users, inactive users and incorrect passwords.
- The current-user endpoint requires a valid JWT and checks that the account remains active.
- Frontend requests attach the access token through the shared Axios client. Client-side role redirects are navigation only; all authorization must be enforced by the backend.

## Required before production
- Configure unique, high-entropy `SECRET_KEY` and `JWT_SECRET_KEY` values through the deployment secret manager. Never commit them.
- Set an explicit production frontend origin; do not use wildcard CORS.
- Define access-token expiry and refresh/revocation policy, rate-limit login and registration, and add monitoring for repeated failures.
- Add administrator provisioning, role changes and account deactivation with audit records before enabling staff/admin accounts.
- Use HTTPS and secure deployment configuration. Do not use real student/alumni records in public development environments.

## Automated checks
`backend/tests/test_auth.py` covers public-role restrictions, input validation, email normalization, duplicate registration, login, current-user access and unauthenticated access. Run with `cd backend && pytest -q`.
