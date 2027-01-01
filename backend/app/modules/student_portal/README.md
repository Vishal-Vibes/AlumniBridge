# Student portal backend and restricted roster import

This module owns Department and StudentRegistryRecord. The roster is restricted identity data, not an application login or public profile. Login accounts are created separately and linked only after verified onboarding.

## Import workflow
1. Place the authoritative CSV in approved encrypted storage outside the repository.
2. Use columns `register_number,full_name,department_code`; registration numbers must be text. Reconcile scientific notation against the authoritative custodian.
3. Provision approved department codes in the departments table before import.
4. Run dry-run from the backend directory:
   `python scripts/import_authorized_register.py --source "D:\Restricted\AlumniBridge\students_validated.csv"`
5. Only after the repository is private, collaborator access reviewed, approval scope documented and migration applied to the approved database, set `ALUMNIBRIDGE_IMPORT_APPROVED=1` and run with `--apply --approval-reference "..." --operator "..." `.

The importer refuses files inside the Git repository, rejects duplicate/malformed rows, refuses conflicting updates, uses a single transaction and stores aggregate audit metadata only. It has not been run against real data.
