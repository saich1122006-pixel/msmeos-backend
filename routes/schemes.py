"""
Schemes Routes — Scheme matching, listing, and detail endpoints.
Uses the matching engine from models/scheme.py.
"""

from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from bson import ObjectId
from models.scheme import SCHEMES, match_schemes
from models.sector import SECTOR_DATA

schemes_bp = Blueprint("schemes", __name__)


def get_db():
    return current_app.config["MONGO_DB"]


# ═══════════════ MATCH SCHEMES (Smart Finder) ═══════════════
@schemes_bp.route("/match", methods=["POST"])
@jwt_required(optional=True)
def find_matching_schemes():
    """
    Match schemes based on user profile answers.
    Body: { industry, stage, funding, state }
    Returns ranked list of matching schemes with scores.
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    db = get_db()

    industry = data.get("industry", "")
    stage = data.get("stage", "")
    funding = data.get("funding", "")
    state = data.get("state", "")

    if not industry or not stage:
        return jsonify({"error": "Industry and stage are required"}), 400

    # Save answers to user profile only if logged in
    if user_id:
        try:
            db["users"].update_one(
                {"_id": ObjectId(user_id)},
                {"$set": {
                    "profile.industry": industry,
                    "profile.stage": stage,
                    "profile.funding": funding,
                    "profile.state": state,
                    "engagement.hasUsedFinder": True
                }}
            )
        except Exception as e:
            print(f"Failed to update user profile: {e}")

    # Run matching engine
    results = match_schemes(industry, stage, funding, state)

    # Calculate total funding potential
    total_funding = calculate_total_funding(results[:4])

    return jsonify({
        "schemes": results[:6],  # Return top 6 matches
        "totalMatches": len(results),
        "totalFunding": total_funding,
        "profile": {
            "industry": industry,
            "stage": stage,
            "funding": funding,
            "state": state
        }
    }), 200


# ═══════════════ GET ALL SCHEMES ═══════════════
@schemes_bp.route("/", methods=["GET"])
def get_all_schemes():
    """Get all available schemes (no auth required for browsing)."""
    schemes_list = []
    for scheme_id, scheme in SCHEMES.items():
        clean_scheme = {
            k: v for k, v in scheme.items()
            if k not in ["eligibleIndustries", "eligibleStages",
                         "eligibleFunding", "eligibleStates", "baseScore"]
        }
        clean_scheme["id"] = scheme_id
        schemes_list.append(clean_scheme)

    return jsonify({"schemes": schemes_list, "total": len(schemes_list)}), 200

# ═══════════════ GET SECTOR DATA ═══════════════
@schemes_bp.route("/sectors", methods=["GET"])
def get_all_sectors():
    """Get all sector details and guidance."""
    return jsonify({"sectors": SECTOR_DATA}), 200


# ═══════════════ GET SCHEME BY ID ═══════════════
@schemes_bp.route("/<scheme_id>", methods=["GET"])
def get_scheme_detail(scheme_id):
    """Get detailed information about a specific scheme."""
    scheme = SCHEMES.get(scheme_id)
    if not scheme:
        return jsonify({"error": f"Scheme '{scheme_id}' not found"}), 404

    return jsonify({
        "scheme": {
            k: v for k, v in scheme.items()
            if k not in ["eligibleIndustries", "eligibleStages",
                         "eligibleFunding", "eligibleStates", "baseScore"]
        }
    }), 200


# ═══════════════ GET SCHEMES BY SECTOR ═══════════════
@schemes_bp.route("/sector/<sector>", methods=["GET"])
def get_schemes_by_sector(sector):
    """Get all schemes for a specific sector/industry."""
    results = []
    for scheme_id, scheme in SCHEMES.items():
        if sector in scheme.get("eligibleIndustries", []):
            results.append({
                k: v for k, v in scheme.items()
                if k not in ["eligibleIndustries", "eligibleStages",
                             "eligibleFunding", "eligibleStates", "baseScore"]
            })

    return jsonify({
        "sector": sector,
        "schemes": results,
        "total": len(results)
    }), 200


# ═══════════════ HELPERS ═══════════════
def calculate_total_funding(schemes):
    """Estimate total funding potential from matched schemes."""
    total = 0
    for s in schemes:
        amount_str = s.get("amount", "")
        if "Crore" in amount_str or "Crores" in amount_str:
            total += 10000000  # 1 crore
        elif "Lakhs" in amount_str or "Lakh" in amount_str:
            # Extract number
            import re
            nums = re.findall(r"[\d.]+", amount_str)
            if nums:
                total += int(float(nums[-1]) * 100000)
        elif "₹" in amount_str:
            import re
            nums = re.findall(r"[\d,]+", amount_str.replace(",", ""))
            if nums:
                total += int(nums[-1])

    # Format
    if total >= 10000000:
        return f"₹{total // 10000000} Crore+"
    elif total >= 100000:
        return f"₹{total // 100000} Lakhs+"
    elif total > 0:
        return f"₹{total:,}"
    return "Varies by scheme"
