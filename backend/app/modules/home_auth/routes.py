from flask import Blueprint,jsonify,request
from flask_jwt_extended import create_access_token,get_jwt_identity,jwt_required
from sqlalchemy import select
from ...core.extensions import db
from .models import User
auth_bp=Blueprint("auth",__name__)
ALLOWED_ROLES={"student","alumni"}
@auth_bp.post("/register")
def register():
    data=request.get_json(silent=True) or {}
    name=(data.get("full_name") or "").strip(); email=(data.get("email") or "").strip(); password=data.get("password") or ""
    role=data.get("role","student")
    if not name or not email or len(password)<8:
        return jsonify({"error":{"code":"VALIDATION_ERROR","message":"Name, email and password of at least 8 characters are required."}}),400
    if role not in ALLOWED_ROLES:
        return jsonify({"error":{"code":"INVALID_ROLE","message":"Public registration is limited to student and alumni roles."}}),400
    if db.session.scalar(select(User).where(User.email==email.lower())):
        return jsonify({"error":{"code":"EMAIL_EXISTS","message":"An account with this email already exists."}}),409
    user=User(full_name=name,email=email.lower(),role=role); user.set_password(password)
    db.session.add(user); db.session.commit()
    return jsonify({"user":user.to_dict(),"access_token":create_access_token(identity=user.id)}),201
@auth_bp.post("/login")
def login():
    data=request.get_json(silent=True) or {}
    email=data.get("email","").strip().lower(); password=data.get("password","")
    user=db.session.scalar(select(User).where(User.email==email))
    if not user or not user.is_active or not user.check_password(password):
        return jsonify({"error":{"code":"INVALID_CREDENTIALS","message":"Email or password is incorrect."}}),401
    return jsonify({"user":user.to_dict(),"access_token":create_access_token(identity=user.id)}),200
@auth_bp.get("/me")
@jwt_required()
def me():
    user=db.session.get(User,get_jwt_identity())
    if not user or not user.is_active:
        return jsonify({"error":{"code":"USER_NOT_FOUND","message":"Account is unavailable."}}),404
    return jsonify({"user":user.to_dict()}),200
