"""
CIBIL Routes — Logic to calculate dynamic CIBIL score based on documents, profile, and engagement.
"""

from flask import Blueprint, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from bson import ObjectId

cibil_bp = Blueprint("cibil", __name__)


def get_db():
    return current_app.config["MONGO_DB"]


# ═══════════════ CIBIL SCORING CONSTANTS ═══════════════
DOC_WEIGHTS = {
    "aadhaar": 35,
    "pan": 35,
    "udyam": 40,
    "project_report": 30,
    "bank_statement": 35,
    "passport_photo": 15,
    "address_proof": 20
}  # Max 210


@cibil_bp.route("/score", methods=["GET"])
@jwt_required()
def calculate_score():
    """Calculate and return the dynamic CIBIL score."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    try:
        # 1. Documents (Max 210)
        docs = user.get("documents", {})
        doc_score = sum(weight for doc_id, weight in DOC_WEIGHTS.items() if docs.get(doc_id) is not None)

        # 2. Udyam Registration (Max 90)
        udyam_score = 0
        if user.get("udyamRegistered", False):
            udyam_score += 70
        if docs.get("udyam") is not None:
            udyam_score += 20
        udyam_score = min(90, udyam_score)

        # 3. Profile (Max 90)
        profile = user.get("profile", {})
        profile_score = 0
        if profile.get("industry"): profile_score += 25
        if profile.get("stage"): profile_score += 25
        if profile.get("funding"): profile_score += 20
        if profile.get("state"): profile_score += 20
        profile_score = min(90, profile_score)

        # 4. Maturity (Max 120)
        maturity_score = 0
        stage = profile.get("stage", "")
        if stage == "idea": maturity_score = 15
        elif stage == "startup": maturity_score = 45
        elif stage == "small": maturity_score = 85
        elif stage == "growth": maturity_score = 120
        
        industry = profile.get("industry", "")
        if industry in ["manufacturing", "software"]:
            maturity_score = min(120, maturity_score + 10)

        # 5. Tracker (Max 60)
        steps = user.get("tracker", {}).get("steps", [])
        tracker_done = sum(1 for s in steps if s.get("status") == "done")
        tracker_score = min(60, tracker_done * 10)

        # 6. Engagement (Max 30)
        engagement = user.get("engagement", {})
        engagement_score = 0
        if engagement.get("hasUsedFinder"): engagement_score += 10
        if engagement.get("hasChatInteraction"): engagement_score += 10
        if engagement.get("hasCheckedPayment"): engagement_score += 10
        engagement_score = min(30, engagement_score)

        # Total Calculation
        BASE_SCORE = 300
        earned = doc_score + udyam_score + profile_score + maturity_score + tracker_score + engagement_score
        final_score = min(900, max(300, BASE_SCORE + earned))

        # Factor UI calculations
        f1_pct = min(100, round(((doc_score + udyam_score) / 300) * 100))
        
        funding_fit = 0
        funding = profile.get("funding", "")
        if funding == "under5": funding_fit = 20
        elif funding == "5to25": funding_fit = 15
        elif funding == "25to1cr": funding_fit = 10
        elif funding == "above1cr": funding_fit = 5
        f2_pct = min(100, round(((profile_score + funding_fit) / 110) * 100))
        
        f3_pct = min(100, round((maturity_score / 120) * 100))
        f4_pct = min(100, round(((tracker_score + engagement_score) / 90) * 100))

        db["users"].update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"cibilScore": final_score}}
        )

        return jsonify({
            "score": final_score,
            "status": "Good Score" if final_score > 650 else "Average Score" if final_score > 500 else "Needs Improvement",
            "factors": {
                "f1": f1_pct,
                "f2": f2_pct,
                "f3": f3_pct,
                "f4": f4_pct
            },
            "breakdown": {
                "documents": doc_score,
                "udyam": udyam_score,
                "profile": profile_score,
                "maturity": maturity_score,
                "tracker": tracker_score,
                "engagement": engagement_score
            }
        }), 200

    except Exception as e:
        return jsonify({"error": "Failed to calculate score", "details": str(e)}), 500
