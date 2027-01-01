# AlumniBridge security baseline

- Keep the repository private while approved personal data is in operational use.
- Use synthetic data in CI, screenshots, PRs and developer demos.
- Use per-user accounts; never share GitHub credentials, database credentials or JWT secrets.
- Store secrets in local environment variables or approved secret storage. Rotate any credential accidentally committed.
- PostgreSQL should not be exposed publicly; restrict network access to approved application hosts.
- Enforce JWT authentication, server-side role checks and record ownership checks for every protected API.
- Use HTTPS in deployed environments and TLS for remote database connections.
- Restrict resume/resource uploads by type, size and storage access; do not serve arbitrary executable content.
- Keep PII out of application logs, analytics events, error traces and AI prompts.
- Add audit events for admin approvals, data imports, access changes and sensitive record changes.
- Back up the database securely; test restore and enforce the approved retention schedule.
