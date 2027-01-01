# Data classification, approved source handling and seed-data policy

## Current repository visibility
The GitHub repository is public. Do not commit the uploaded senior/student register, real names, register numbers, contact details, resumes, or any derived row-level dataset to this repository while it is public.

The project lead reports that the register was requested from seniors/HR and approved for project use. Record the approval source, date, scope, permitted users, permitted purposes, retention period and any onward-sharing restrictions in the college-approved internal data register. This note is not itself proof of institutional authorization.

## Development
- Use synthetic, fictional data only in GitHub, tests, screenshots, demos and CI.
- Synthetic identifiers must be visibly fake (e.g. STU-DEMO-0001); never use real register numbers.
- Never generate synthetic names by lightly altering real names.
- Keep real source files in an institution-approved restricted storage location with access limited to named authorized people.
- Do not send real records to external AI services or third-party APIs unless the approval explicitly covers that processing and the service has been reviewed.
- Do not place real data in GitHub issues, PRs, logs, screenshots, Postman collections, fixtures or error traces.

## Authorized import design (not yet enabled)
Before importing real records, verify:
1. Written approval and data-sharing scope from the appropriate college authority/HR/data owner.
2. The repository is private and access is limited to authorized contributors (changing visibility requires an owner decision).
3. A secure import path outside Git, encrypted storage, least-privilege DB access and audit logging.
4. A field-level data dictionary and correction workflow for malformed identifiers.
5. Purpose limitation, retention/deletion process and incident contact.

Store register numbers as text. Never convert them to floating-point numbers or scientific notation. Reconcile any scientific-notation values against the original authoritative source before import; do not guess missing digits.

## Data minimization
Only ingest fields needed for a specific approved workflow. For mentor matching, use skills/interests/career preferences and availability; do not expose register numbers or direct identifiers to the matching model. Use pseudonymous internal IDs where possible.
