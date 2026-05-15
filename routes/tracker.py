"""
Tracker Routes — Application step tracking (mark done/pending, get progress).
"""

from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from bson import ObjectId

tracker_bp = Blueprint("tracker", __name__)

def get_db():
    return current_app.config["MONGO_DB"]

DEFAULT_STEPS = [
    {"id": "udyam_registration", "label": "Udyam Registration", "desc": "MSME Certificate obtained", "status": "pending"},
    {"id": "gst_registration", "label": "GST Registration", "desc": "GST Number active", "status": "pending"},
    {"id": "documents_upload", "label": "Documents Upload", "desc": "Project report, bank statements missing", "status": "pending"},
    {"id": "bank_verification", "label": "Bank Verification", "desc": "Bank statement needs update", "status": "pending"},
    {"id": "scheme_application", "label": "Scheme Application", "desc": "PMEGP/MUDRA not yet applied", "status": "pending"},
    {"id": "final_submission", "label": "Final Submission", "desc": "Submit to bank / portal", "status": "pending"}
]

@tracker_bp.route("/", methods=["GET"])
@jwt_required()
def get_tracker():
    """Get application tracker steps and overall progress."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    steps = user.get("tracker", {}).get("steps", DEFAULT_STEPS)
    done = sum(1 for s in steps if s["status"] == "done")
    total = len(steps)
    pct = round((done / total) * 100) if total > 0 else 0

    return jsonify({"steps": steps, "doneCount": done, "totalCount": total, "progressPct": pct}), 200

@tracker_bp.route("/step", methods=["PUT"])
@jwt_required()
def update_step():
    """Update a tracker step's status. Body: { stepId, status: 'done'|'pending'|'warn' }"""
    user_id = get_jwt_identity()
    data = request.get_json()
    db = get_db()

    step_id = data.get("stepId", "")
    new_status = data.get("status", "done")
    if new_status not in ["done", "pending", "warn"]:
        return jsonify({"error": "Status must be done, pending, or warn"}), 400

    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    steps = user.get("tracker", {}).get("steps", DEFAULT_STEPS)
    updated = False
    for step in steps:
        if step["id"] == step_id:
            step["status"] = new_status
            updated = True
            break

    if not updated:
        return jsonify({"error": f"Step '{step_id}' not found"}), 404

    db["users"].update_one({"_id": ObjectId(user_id)}, {"$set": {"tracker.steps": steps}})

    done = sum(1 for s in steps if s["status"] == "done")
    pct = round((done / len(steps)) * 100) if steps else 0

    return jsonify({"message": f"Step updated to {new_status}", "steps": steps, "progressPct": pct}), 200

@tracker_bp.route("/next", methods=["POST"])
@jwt_required()
def mark_next_done():
    """Mark the next pending step as done (convenience endpoint)."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    steps = user.get("tracker", {}).get("steps", DEFAULT_STEPS)
    marked = False
    for step in steps:
        if step["status"] != "done":
            step["status"] = "done"
            marked = True
            break

    if not marked:
        return jsonify({"message": "All steps already completed!", "progressPct": 100}), 200

    db["users"].update_one({"_id": ObjectId(user_id)}, {"$set": {"tracker.steps": steps}})
    done = sum(1 for s in steps if s["status"] == "done")
    pct = round((done / len(steps)) * 100)

    return jsonify({"message": "Next step marked as done", "steps": steps, "progressPct": pct}), 200

@tracker_bp.route("/suggestion", methods=["GET"])
@jwt_required()
def get_ai_suggestion():
    """Get AI suggestion based on current tracker state."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    steps = user.get("tracker", {}).get("steps", DEFAULT_STEPS)
    docs = user.get("documents", {})
    pending = [s for s in steps if s["status"] != "done"]

    if not pending:
        suggestion = "🎉 All steps complete! Your application is ready for final review and submission."
    else:
        next_step = pending[0]
        missing_docs = [k for k, v in docs.items() if v is None]
        if "documents_upload" in [s["id"] for s in pending] and missing_docs:
            doc_names = ", ".join(missing_docs[:3])
            suggestion = f"📋 Upload missing documents ({doc_names}) to unlock the next steps. This will also boost your CIBIL score."
        elif next_step["id"] == "bank_verification":
            suggestion = "🏦 Update your bank statement (last 6 months) to proceed with bank verification."
        elif next_step["id"] == "scheme_application":
            suggestion = "🎯 Your documents are in order! Apply for your matched scheme on the official portal."
        else:
            suggestion = f"➡️ Next: {next_step['label']} — {next_step['desc']}"

    return jsonify({"suggestion": suggestion, "pendingCount": len(pending)}), 200
