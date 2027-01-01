from datetime import datetime, timezone
from uuid import uuid4
from ...core.extensions import db

class Department(db.Model):
    __tablename__ = "departments"
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid4()))
    code = db.Column(db.String(24), unique=True, nullable=False, index=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    is_active = db.Column(db.Boolean, nullable=False, default=True)

class StudentRegistryRecord(db.Model):
    """Restricted roster record; not an application login or public profile."""
    __tablename__ = "student_registry_records"
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid4()))
    register_number = db.Column(db.String(32), unique=True, nullable=False, index=True)
    full_name = db.Column(db.String(120), nullable=False)
    department_id = db.Column(db.String(36), db.ForeignKey("departments.id", ondelete="RESTRICT"), nullable=False, index=True)
    linked_user_id = db.Column(db.String(36), db.ForeignKey("users.id", ondelete="SET NULL"), nullable=True, unique=True)
    source_reference = db.Column(db.String(120), nullable=False)
    imported_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    imported_by = db.Column(db.String(120), nullable=False)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    department = db.relationship("Department", lazy="joined")
    linked_user = db.relationship("User", lazy="joined")

class DataImportAudit(db.Model):
    __tablename__ = "data_import_audits"
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid4()))
    source_sha256 = db.Column(db.String(64), nullable=False)
    approval_reference = db.Column(db.String(120), nullable=False)
    operator = db.Column(db.String(120), nullable=False)
    total_rows = db.Column(db.Integer, nullable=False)
    inserted_rows = db.Column(db.Integer, nullable=False)
    unchanged_rows = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    notes = db.Column(db.String(500), nullable=True)
