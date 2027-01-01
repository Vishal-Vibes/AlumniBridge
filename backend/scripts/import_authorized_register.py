"""Transactional import of a validated, restricted student register CSV.

Never commit source CSVs. Dry-run is default. --apply additionally requires
ALUMNIBRIDGE_IMPORT_APPROVED=1, an approval reference, and an operator identity.
"""
from __future__ import annotations
import argparse, csv, hashlib, os, re, sys
from pathlib import Path
from app import create_app
from app.core.extensions import db
from app.modules.student_portal.models import Department, StudentRegistryRecord, DataImportAudit

REQUIRED = {"register_number", "full_name", "department_code"}
SCIENTIFIC_NOTATION = re.compile(r"^[+-]?\\d+(?:\\.\\d+)?[eE][+-]?\\d+$")

def load_rows(path: Path):
    rows, seen = [], set()
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not REQUIRED.issubset(set(reader.fieldnames or [])):
            raise ValueError("CSV must contain register_number, full_name, department_code.")
        for line, raw in enumerate(reader, 2):
            row = {k: (raw.get(k) or "").strip() for k in REQUIRED}
            reg = row["register_number"]
            if not reg or not row["full_name"] or not row["department_code"]:
                raise ValueError(f"Row {line}: required field missing.")
            if SCIENTIFIC_NOTATION.fullmatch(reg):
                raise ValueError(f"Row {line}: scientific notation identifier; reconcile with source.")
            if reg in seen:
                raise ValueError(f"Row {line}: duplicate register number.")
            seen.add(reg); rows.append(row)
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source", required=True, type=Path)
    p.add_argument("--approval-reference")
    p.add_argument("--operator")
    p.add_argument("--apply", action="store_true")
    args=p.parse_args()
    source=args.source.resolve()
    repo=Path(__file__).resolve().parents[2]
    if repo == source or repo in source.parents:
        print("Refusing to import a file inside the Git repository.", file=sys.stderr); return 2
    if not source.is_file(): print("Source file not found.", file=sys.stderr); return 2
    try: rows=load_rows(source)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr); return 2
    digest=hashlib.sha256(source.read_bytes()).hexdigest()
    app=create_app()
    with app.app_context():
        missing=sorted({r["department_code"] for r in rows if not Department.query.filter_by(code=r["department_code"],is_active=True).first()})
        if missing:
            print("Unknown department codes; seed/approve department mapping first: "+", ".join(missing),file=sys.stderr); return 2
        existing={r.register_number:r for r in StudentRegistryRecord.query.filter(StudentRegistryRecord.register_number.in_([x["register_number"] for x in rows])).all()}
        changed=[x["register_number"] for x in rows if x["register_number"] in existing and (existing[x["register_number"]].full_name != x["full_name"] or existing[x["register_number"]].department.code != x["department_code"])]
        if changed:
            print(f"{len(changed)} existing records differ. No overwrite performed; reconcile with data custodian.",file=sys.stderr); return 2
        inserted=sum(1 for x in rows if x["register_number"] not in existing)
        unchanged=len(rows)-inserted
        print(f"Source SHA-256: {digest}")
        print(f"Validated rows: {len(rows)}; new: {inserted}; unchanged: {unchanged}")
        if not args.apply:
            print("DRY RUN: no database changes made."); return 0
        if os.getenv("ALUMNIBRIDGE_IMPORT_APPROVED") != "1" or not args.approval_reference or not args.operator:
            print("Apply blocked: set ALUMNIBRIDGE_IMPORT_APPROVED=1 and provide --approval-reference and --operator.",file=sys.stderr); return 2
        try:
            for x in rows:
                if x["register_number"] in existing: continue
                dept=Department.query.filter_by(code=x["department_code"],is_active=True).one()
                db.session.add(StudentRegistryRecord(register_number=x["register_number"],full_name=x["full_name"],department_id=dept.id,source_reference=args.approval_reference,imported_by=args.operator))
            db.session.add(DataImportAudit(source_sha256=digest,approval_reference=args.approval_reference,operator=args.operator,total_rows=len(rows),inserted_rows=inserted,unchanged_rows=unchanged,status="completed"))
            db.session.commit()
        except Exception:
            db.session.rollback()
            print("Import transaction rolled back. Check restricted server logs without recording row-level PII.",file=sys.stderr)
            return 1
        print("Import committed. Only aggregate counts are displayed.")
    return 0

if __name__=="__main__": raise SystemExit(main())
