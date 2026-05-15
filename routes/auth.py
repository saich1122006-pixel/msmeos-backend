"""
Authentication Routes — Register, Login, Google Auth, Logout
Handles user signup/login with password hashing and JWT tokens.
"""

from flask import Blueprint, request, jsonify, current_app
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import (
    create_access_token, create_refresh_token,
    jwt_required, get_jwt_identity
)
from models.user import user_schema, user_response
from datetime import datetime, timedelta
from bson import ObjectId

auth_bp = Blueprint("auth", __name__)


def get_db():
    return current_app.config["MONGO_DB"]


# ═══════════════ REGISTER ═══════════════
@auth_bp.route("/register", methods=["POST"])
def register():
    """Register a new user with email/phone and password."""
    data = request.get_json()

    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    business_type = data.get("businessType", "")
    phone = data.get("phone", "")

    # Validation
    if not name or not email or not password:
        return jsonify({"error": "Name, email, and password are required"}), 400

    if len(password) < 6:
        return jsonify({"error": "Password must be at least 6 characters"}), 400

    db = get_db()
    users = db["users"]

    # Check if user already exists
    existing = users.find_one({"email": email})
    if existing:
        return jsonify({"error": "This email is already registered. Try signing in."}), 409

    # Create user document
    password_hash = generate_password_hash(password)
    now = datetime.utcnow()

    user_doc = user_schema(name, email, password_hash, business_type, phone)
    user_doc["createdAt"] = now
    user_doc["lastLogin"] = now

    result = users.insert_one(user_doc)
    user_id = str(result.inserted_id)

    # Generate JWT tokens
    access_token = create_access_token(
        identity=user_id,
        expires_delta=timedelta(days=7)
    )
    refresh_token = create_refresh_token(identity=user_id)

    return jsonify({
        "message": "Account created successfully!",
        "user": {
            "id": user_id,
            "name": name,
            "email": email,
            "businessType": business_type
        },
        "accessToken": access_token,
        "refreshToken": refresh_token
    }), 201


# ═══════════════ LOGIN ═══════════════
@auth_bp.route("/login", methods=["POST"])
def login():
    """Login with email and password."""
    data = request.get_json()

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    db = get_db()
    users = db["users"]

    user = users.find_one({"email": email})
    if not user:
        return jsonify({"error": "No account found with this email. Please sign up."}), 404

    if not check_password_hash(user["password"], password):
        return jsonify({"error": "Incorrect password. Please try again."}), 401

    # Update last login
    users.update_one(
        {"_id": user["_id"]},
        {"$set": {"lastLogin": datetime.utcnow()}}
    )

    user_id = str(user["_id"])
    access_token = create_access_token(
        identity=user_id,
        expires_delta=timedelta(days=7)
    )
    refresh_token = create_refresh_token(identity=user_id)

    return jsonify({
        "message": f"Welcome back, {user['name']}!",
        "user": {
            "id": user_id,
            "name": user["name"],
            "email": user["email"],
            "businessType": user.get("businessType", ""),
            "photoURL": user.get("photoURL", "")
        },
        "accessToken": access_token,
        "refreshToken": refresh_token
    }), 200


# ═══════════════ GOOGLE AUTH ═══════════════
@auth_bp.route("/google", methods=["POST"])
def google_auth():
    """
    Handle Google sign-in from frontend.
    Frontend sends Google user data after successful Google popup auth.
    """
    data = request.get_json()

    email = data.get("email", "").strip().lower()
    name = data.get("name", "")
    photo_url = data.get("photoURL", "")
    google_uid = data.get("uid", "")

    if not email:
        return jsonify({"error": "Email is required for Google auth"}), 400

    db = get_db()
    users = db["users"]

    now = datetime.utcnow()
    user = users.find_one({"email": email})

    if user:
        # Existing user — update lastLogin
        users.update_one(
            {"_id": user["_id"]},
            {"$set": {
                "lastLogin": now,
                "photoURL": photo_url or user.get("photoURL", ""),
                "googleUid": google_uid
            }}
        )
        user_id = str(user["_id"])
    else:
        # New user — create account (no password needed for Google auth)
        user_doc = user_schema(name, email, "", "", "")
        user_doc["photoURL"] = photo_url
        user_doc["googleUid"] = google_uid
        user_doc["createdAt"] = now
        user_doc["lastLogin"] = now
        result = users.insert_one(user_doc)
        user_id = str(result.inserted_id)

    access_token = create_access_token(
        identity=user_id,
        expires_delta=timedelta(days=7)
    )
    refresh_token = create_refresh_token(identity=user_id)

    return jsonify({
        "message": f"Welcome, {name}!",
        "user": {
            "id": user_id,
            "name": name,
            "email": email,
            "photoURL": photo_url
        },
        "accessToken": access_token,
        "refreshToken": refresh_token
    }), 200


# ═══════════════ GET CURRENT USER ═══════════════
@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def get_current_user():
    """Get the currently authenticated user's data."""
    user_id = get_jwt_identity()
    db = get_db()

    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"user": user_response(user)}), 200


# ═══════════════ REFRESH TOKEN ═══════════════
@auth_bp.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    """Refresh the access token using a valid refresh token."""
    user_id = get_jwt_identity()
    new_token = create_access_token(
        identity=user_id,
        expires_delta=timedelta(days=7)
    )
    return jsonify({"accessToken": new_token}), 200
