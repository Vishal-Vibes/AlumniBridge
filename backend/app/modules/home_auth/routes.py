from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from email_validator import EmailNotValidError, validate_email

from ...core.extensions import db
from .models import User

auth_bp = Blueprint("auth", __name__)
ALLOWED_ROLES = {"student", "alumni"}
MAX_NAME_LENGTH = 120
MAX_PASSWORD_LENGTH = 128


def _error(code, message, status):
    return jsonify({"error": {"code": code, "message": message}}), status


def _normalise_email(value):
    if not isinstance(value, str):
        raise ValueError("Email address is required.")
    try:
        return validate_email(value.strip(), check_deliverability=False).normalized.lower()
    except EmailNotValidError as exc:
        raise ValueError("Enter a valid email address.") from exc


@auth_bp.post("/register")
def register():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return _error("INVALID_JSON", "A JSON request body is required.", 400)

    name = data.get("full_name")
    password = data.get("password")
    role = data.get("role", "student")

    if not isinstance(name, str) or not name.strip():
        return _error("VALIDATION_ERROR", "Full name is required.", 400)
    name = name.strip()
    if len(name) > MAX_NAME_LENGTH:
        return _error("VALIDATION_ERROR", f"Full name must be {MAX_NAME_LENGTH} characters or fewer.", 400)
    if not isinstance(password, str) or not 8 <= len(password) <= MAX_PASSWORD_LENGTH:
        return _error("VALIDATION_ERROR", f"Password must be between 8 and {MAX_PASSWORD_LENGTH} characters.", 400)
    if not isinstance(role, str) or role not in ALLOWED_ROLES:
        return _error("INVALID_ROLE", "Public registration is limited to student and alumni roles.", 400)
    try:
        email = _normalise_email(data.get("email"))
    except ValueError as exc:
        return _error("VALIDATION_ERROR", str(exc), 400)

    if db.session.scalar(select(User.id).where(User.email == email)):
        return _error("EMAIL_EXISTS", "An account with this email already exists.", 409)

    user = User(full_name=name, email=email, role=role)
    user.set_password(password)
    db.session.add(user)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return _error("EMAIL_EXISTS", "An account with this email already exists.", 409)

    return jsonify({
        "user": user.to_dict(),
        "access_token": create_access_token(identity=user.id),
    }), 201


@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return _error("INVALID_JSON", "A JSON request body is required.", 400)

    try:
        email = _normalise_email(data.get("email"))
    except ValueError:
        return _error("INVALID_CREDENTIALS", "Email or password is incorrect.", 401)

    password = data.get("password")
    if not isinstance(password, str) or not password:
        return _error("INVALID_CREDENTIALS", "Email or password is incorrect.", 401)

    user = db.session.scalar(select(User).where(User.email == email))
    if not user or not user.is_active or not user.check_password(password):
        return _error("INVALID_CREDENTIALS", "Email or password is incorrect.", 401)

    return jsonify({
        "user": user.to_dict(),
        "access_token": create_access_token(identity=user.id),
    }), 200


@auth_bp.get("/me")
@jwt_required()
def me():
    user = db.session.get(User, get_jwt_identity())
    if not user or not user.is_active:
        return _error("USER_NOT_FOUND", "Account is unavailable.", 404)
    return jsonify({"user": user.to_dict()}), 200
