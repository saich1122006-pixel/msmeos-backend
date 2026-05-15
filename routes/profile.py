"""
Profile Routes — Update business profile, Udyam status, Smart Finder answers
"""

from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from bson import ObjectId
from models.user import user_response

profile_bp = Blueprint("profile", __name__)


def get_db():
    return current_app.config["MONGO_DB"]


# ═══════════════ GET PROFILE ═══════════════
@profile_bp.route("/", methods=["GET"])
@jwt_required()
def get_profile():
    """Get the authenticated user's full profile."""
    user_id = get_jwt_identity()
    db = get_db()

    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({"profile": user_response(user)}), 200


# ═══════════════ UPDATE PROFILE ═══════════════
@profile_bp.route("/", methods=["PUT"])
@jwt_required()
def update_profile():
    """
    Update user profile fields.
    Accepts any of: name, phone, businessType, photoURL
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    db = get_db()

    allowed_fields = ["name", "phone", "businessType", "photoURL"]
    update_data = {k: v for k, v in data.items() if k in allowed_fields}

    if not update_data:
        return jsonify({"error": "No valid fields to update"}), 400

    db["users"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_data}
    )

    user = db["users"].find_one({"_id": ObjectId(user_id)})
    return jsonify({
        "message": "Profile updated successfully",
        "profile": user_response(user)
    }), 200


# ═══════════════ UPDATE BUSINESS PROFILE (Smart Finder answers) ═══════════════
@profile_bp.route("/business", methods=["PUT"])
@jwt_required()
def update_business_profile():
    """
    Save Smart Finder answers: industry, stage, funding, state.
    These are used for scheme matching and CIBIL calculation.
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    db = get_db()

    profile_update = {}
    valid_fields = ["industry", "stage", "funding", "state"]

    for field in valid_fields:
        if field in data:
            profile_update[f"profile.{field}"] = data[field]

    if not profile_update:
        return jsonify({"error": "No valid profile fields provided"}), 400

    # Also mark finder as used for engagement tracking
    profile_update["engagement.hasUsedFinder"] = True

    db["users"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": profile_update}
    )

    user = db["users"].find_one({"_id": ObjectId(user_id)})
    return jsonify({
        "message": "Business profile updated",
        "profile": user.get("profile", {})
    }), 200


# ═══════════════ UPDATE UDYAM STATUS ═══════════════
@profile_bp.route("/udyam", methods=["PUT"])
@jwt_required()
def update_udyam_status():
    """Update Udyam registration status (true/false)."""
    user_id = get_jwt_identity()
    data = request.get_json()
    db = get_db()

    has_udyam = data.get("udyamRegistered", False)

    db["users"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"udyamRegistered": has_udyam}}
    )

    return jsonify({
        "message": "Udyam status updated",
        "udyamRegistered": has_udyam
    }), 200
