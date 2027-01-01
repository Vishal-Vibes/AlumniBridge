# Authorized student register import runbook

## Current status
Prepared, not executed. No real source file or row-level data is committed to this repository. The project lead reports that the senior/HR source was approved for project use. Before processing, keep the written approval evidence in the institution's restricted records and confirm its scope: fields, purpose, named users, storage location, onward sharing, retention and deletion.

## Repository privacy prerequisite
The repository was public when this runbook was prepared. Before any real data is copied into a clone, issue, PR, CI runner, artifact, screenshot or database dump, the owner must change repository visibility to Private and verify it in GitHub repository settings. Then audit collaborators, remove anyone not authorized, and require individual GitHub accounts with least-privilege access. Private GitHub access is not a substitute for college approval.

## Source file handling
1. Obtain the authoritative CSV/XLSX export from the authorized senior/HR custodian; do not transcribe values from a PDF when a source export exists.
2. Store the original in an encrypted, access-controlled location outside the repository.
3. Keep a read-only original and record custodian, received date, approval reference, file checksum and authorized purpose in the restricted data register.
4. Create a working copy with only required columns: register_number, full_name, department_code. Do not include phone, personal email, address, marks or other unnecessary fields.
5. Treat registration numbers as text end-to-end. If the PDF/export shows scientific notation or lost leading zeros, stop and reconcile with the authoritative custodian. Never infer missing digits.

## Validate before import
Run from repository root:
```powershell
python backend/scripts/validate_authorized_register.py --source "D:\Restricted\AlumniBridge\students.csv" --output "D:\Restricted\AlumniBridge\students_validated.csv"
```
The script is dry-run by default. It checks required columns, missing values, scientific-notation identifiers and duplicate register numbers without printing names or identifiers. Resolve all issues against the authoritative source.

After authorized review:
```powershell
python backend/scripts/validate_authorized_register.py --source "D:\Restricted\AlumniBridge\students.csv" --output "D:\Restricted\AlumniBridge\students_validated.csv" --write
```
Keep both files outside the Git repository. Do not attach them to ChatGPT, GitHub or public issue trackers.

## Database import gate — not yet implemented
The final PostgreSQL import must be implemented only after the shared schema migration is approved. It must:
- Use a dedicated least-privilege import DB role and TLS where supported.
- Read credentials from environment variables, never command-line arguments or committed files.
- Default to dry-run; require explicit `--apply` to write.
- Use a transaction and roll back on any validation/constraint error.
- Upsert only on a reviewed stable key; do not silently overwrite names/departments.
- Report aggregate counts only; never log names, register numbers or full rows.
- Create an audit record with operator, timestamp, approval reference, source checksum, row counts and outcome, without copying the source data into logs.
- Verify row counts and sample records through authorized restricted access.
- Provide a documented correction and deletion process.

## Access and retention
Only named project members whose role requires the data may access it. Matching services should use internal pseudonymous IDs and profile attributes, not register numbers or direct identifiers. Do not send identifiable records to an LLM or external embedding service unless approval explicitly covers that processor and its data handling. Define retention and deletion with the college custodian before import.

## Completion checklist
- [ ] Written approval scope documented in restricted records.
- [ ] Repository changed to private and visibility verified.
- [ ] Collaborators reviewed and access limited to authorized people.
- [ ] Source stored outside Git in approved encrypted storage.
- [ ] Original source checksum recorded.
- [ ] Required columns and department mapping confirmed.
- [ ] Scientific-notation/format issues resolved against authoritative source.
- [ ] Validation dry-run clean.
- [ ] Shared schema and migration reviewed.
- [ ] Transactional import implementation reviewed and tested with synthetic data.
- [ ] Authorized import executed by approved operator.
- [ ] Audit and retention/deletion arrangements verified.
