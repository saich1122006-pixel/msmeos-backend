"""
Tracker Routes — Application step tracking (mark done/pending, get progress).
"""

import copy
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

def get_user_steps(user):
    """Safely retrieves steps from user document, fallback to deepcopied DEFAULT_STEPS."""
    steps = user.get("tracker", {}).get("steps")
    if not steps:
        steps = copy.deepcopy(DEFAULT_STEPS)
    return steps

@tracker_bp.route("/", methods=["GET"])
@jwt_required()
def get_tracker():
    """Get application tracker steps and overall progress."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    steps = get_user_steps(user)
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

    steps = get_user_steps(user)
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
    """Mark the next pending step as done after performing real verification checks."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    steps = get_user_steps(user)
    docs = user.get("documents", {}) or {}
    
    # 1. Identify which step is the next one to complete
    next_step = None
    for step in steps:
        if step["status"] != "done":
            next_step = step
            break

    if not next_step:
        return jsonify({"message": "All steps already completed!", "progressPct": 100}), 200

    # 2. Perform rigorous verification checks depending on the step
    if next_step["id"] == "udyam_registration":
        # Check if Udyam is linked
        if not user.get("udyamRegistered", False) or not user.get("udyamNumber"):
            return jsonify({
                "error": "⚠️ Udyam Registration is not linked! Please go to the 'Udyam Portal' section in the Profile Menu, enter your credentials, and link your business first."
            }), 400
            
    elif next_step["id"] == "gst_registration":
        # Check if GST Certificate / Business Address Proof is uploaded
        if not docs.get("address_proof"):
            return jsonify({
                "error": "⚠️ Business Address / GST Certificate is missing! Please upload your 'Address Proof (Business)' in the Document Vault first to verify your active registration status."
            }), 400
            
    elif next_step["id"] == "documents_upload":
        # Check if critical documents are uploaded
        critical_docs = ["aadhaar", "pan", "passport_photo", "project_report"]
        missing_labels = []
        
        # Hardcoded dictionary copy to decouple from documents import if needed
        DOC_LABELS = {
            "aadhaar": "Aadhaar Card", "pan": "PAN Card",
            "udyam": "Udyam Certificate", "project_report": "Project Report",
            "bank_statement": "Bank Statement (6m)", "passport_photo": "Passport Photo",
            "address_proof": "Address Proof (Business)"
        }
        
        for d in critical_docs:
            if not docs.get(d):
                missing_labels.append(DOC_LABELS.get(d, d))
        
        if missing_labels:
            return jsonify({
                "error": f"⚠️ Document upload incomplete! Please upload required files: {', '.join(missing_labels)} in the Document Vault first."
            }), 400
            
    elif next_step["id"] == "bank_verification":
        # Check if bank statement is uploaded
        if not docs.get("bank_statement"):
            return jsonify({
                "error": "⚠️ Bank statement missing! Please upload your 6-Month Bank Statement in the Document Vault first to complete bank verification."
            }), 400

    # 3. If all checks passed, update step status to "done"
    for step in steps:
        if step["id"] == next_step["id"]:
            step["status"] = "done"
            break

    db["users"].update_one({"_id": ObjectId(user_id)}, {"$set": {"tracker.steps": steps}})
    done = sum(1 for s in steps if s["status"] == "done")
    pct = round((done / len(steps)) * 100)

    return jsonify({"message": f"Successfully verified and completed: {next_step['label']}!", "steps": steps, "progressPct": pct}), 200

@tracker_bp.route("/suggestion", methods=["GET"])
@jwt_required()
def get_ai_suggestion():
    """Get AI suggestion based on current tracker state."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    steps = get_user_steps(user)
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


def generate_ai_advice(scheme, status, bank, progress, next_step):
    """
    Generates intelligent AI audit analysis and actionable advice
    based on the scheme application status and potential bottlenecks.
    """
    advice = {
        "status": "info",  # info, warning, success, error
        "issueDetected": False,
        "issueTitle": None,
        "analysis": "",
        "actionSteps": [],
        "cibilScoreImpact": None,
        "timeToResolve": "2-4 business days"
    }

    if "PMEGP" in scheme or "Employment Generation" in scheme:
        if status == "Under Review by DIC":
            advice.update({
                "status": "warning",
                "issueDetected": True,
                "issueTitle": "Physical Verification Queue",
                "analysis": "The District Industries Centre (DIC) has placed your application in the field verification queue. A local inspector needs to verify your business physical location.",
                "actionSteps": [
                    "Ensure your office/factory sign board matches your Udyam Registered name exactly.",
                    "Keep hard copies of Udyam Certificate, electricity bill, and rental deed ready at your location.",
                    "Assign a primary contact person to handle the inspection call."
                ],
                "cibilScoreImpact": "+10 CIBIL points after linkage",
                "timeToResolve": "5-7 business days"
            })
        elif status == "Approved by DIC & Forwarded to Bank":
            advice.update({
                "status": "warning",
                "issueDetected": True,
                "issueTitle": "Bank Appraisal Review",
                "analysis": "Your application was forwarded to State Bank of India. The bank requires validation of your Detailed Project Report (DPR) to assess debt service capability.",
                "actionSteps": [
                    "Download and print the Detailed Project Report (DPR) from your MSME OS portal.",
                    "Contact SBI branch loan officer to request an in-person meeting.",
                    "Prepare your business projection details (sales estimate, operating costs)."
                ],
                "cibilScoreImpact": "+20 CIBIL points after loan linkage",
                "timeToResolve": "7-10 business days"
            })
        elif status == "Sanctioned & Subsidy Released":
            advice.update({
                "status": "success",
                "issueDetected": False,
                "issueTitle": "Subsidy Released Successfully",
                "analysis": "Congratulations! Canara Bank has sanctioned your loan and released the PMEGP margin money (subsidy).",
                "actionSteps": [
                    "Coordinate with Canara Bank to sign the term loan and working capital agreements.",
                    "Complete the mandatory Entrepreneurship Development Programme (EDP) training online.",
                    "Ensure monthly interest and installment payments are paid on time to keep the 25% subsidy locked."
                ],
                "cibilScoreImpact": "+45 CIBIL points after first 3 timely EMIs",
                "timeToResolve": "Immediate"
            })
    elif "MUDRA" in scheme:
        if status == "Document Verification Pending":
            advice.update({
                "status": "error",
                "issueDetected": True,
                "issueTitle": "Bank Statement Format Issue",
                "analysis": "Bank of Baroda rejected the last upload because the bank statement (6m) was encrypted or lacked a clear bank stamp/IFSC code.",
                "actionSteps": [
                    "Upload a clean, password-free PDF statement directly exported from your net banking.",
                    "Ensure the statement contains your official business name matching the Udyam Certificate.",
                    "If details are not clear, visit Bank of Baroda branch and request a stamped physical copy to upload."
                ],
                "cibilScoreImpact": "+15 CIBIL points upon verification approval",
                "timeToResolve": "24-48 hours"
            })
        elif status == "In Appraisal Phase":
            advice.update({
                "status": "warning",
                "issueDetected": True,
                "issueTitle": "Level-1 Credit Risk Review",
                "analysis": "Union Bank of India is evaluating your business credit risk by cross-referencing your linked PAN, CIBIL, and historical defaults.",
                "actionSteps": [
                    "Clear any outstanding credit card or personal loan dues immediately.",
                    "Maintain a minimum average balance of 10% of your requested loan amount in your current account.",
                    "Prepare to answer phone verification regarding business operations and daily sales."
                ],
                "cibilScoreImpact": "+25 CIBIL points after final credit sanction",
                "timeToResolve": "3-5 business days"
            })

    return advice


# ═══════════════ TRACK SCHEMES BY UDYAM NUMBER ═══════════════
@tracker_bp.route("/scheme-status", methods=["GET"])
@jwt_required()
def get_udyam_scheme_status():
    """Fetch status of active government scheme applications linked with user's Udyam number."""
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    udyam_registered = user.get("udyamRegistered", False)
    udyam_number = user.get("udyamNumber", "").strip().upper()

    if not udyam_registered or not udyam_number:
        return jsonify({
            "error": "No linked Udyam Registration found. Please link your credentials first."
        }), 400

    # Generate a consistent seed/hash from Udyam Number for realistic mock data
    # (so the same Udyam number always yields the same status tracking)
    import hashlib
    seed_hash = int(hashlib.md5(udyam_number.encode("utf-8")).hexdigest(), 16)
    
    # Generate mock application statuses
    applications = []
    
    # Application 1: PMEGP (always present for this demo)
    ref_1 = f"APP-PMEGP-2026-{seed_hash % 10000:04d}"
    stages_1 = [
        {"status": "Under Review by DIC", "bank": "Punjab National Bank", "amount": "₹20,00,000", "progress": 30, "step": "Field Verification Scheduled"},
        {"status": "Approved by DIC & Forwarded to Bank", "bank": "State Bank of India", "amount": "₹25,00,000", "progress": 65, "step": "Bank Loan Appraisal"},
        {"status": "Sanctioned & Subsidy Released", "bank": "Canara Bank", "amount": "₹15,00,000", "progress": 100, "step": "Completed"}
    ]
    idx_1 = seed_hash % 3
    app_1 = stages_1[idx_1]
    
    applications.append({
        "ref": ref_1,
        "scheme": "Prime Minister's Employment Generation Programme (PMEGP)",
        "amount": app_1["amount"],
        "bank": app_1["bank"],
        "status": app_1["status"],
        "progress": app_1["progress"],
        "nextStep": app_1["step"],
        "lastUpdated": "2026-05-18",
        "aiAdvice": generate_ai_advice("PMEGP", app_1["status"], app_1["bank"], app_1["progress"], app_1["step"])
    })
    
    # Application 2 (only for certain Udyam numbers to simulate variety)
    if seed_hash % 2 == 0:
        ref_2 = f"APP-MUDRA-2026-{((seed_hash >> 4) % 10000):04d}"
        stages_2 = [
            {"status": "Document Verification Pending", "bank": "Bank of Baroda", "amount": "₹8,00,000", "progress": 20, "step": "Submit Bank Statements"},
            {"status": "In Appraisal Phase", "bank": "Union Bank of India", "amount": "₹10,00,000", "progress": 50, "step": "L1 Verification Approval"}
        ]
        idx_2 = (seed_hash >> 2) % 2
        app_2 = stages_2[idx_2]
        applications.append({
            "ref": ref_2,
            "scheme": "MUDRA Yojana (Kishor Category)",
            "amount": app_2["amount"],
            "bank": app_2["bank"],
            "status": app_2["status"],
            "progress": app_2["progress"],
            "nextStep": app_2["step"],
            "lastUpdated": "2026-05-17",
            "aiAdvice": generate_ai_advice("MUDRA", app_2["status"], app_2["bank"], app_2["progress"], app_2["step"])
        })

    return jsonify({
        "udyamNumber": udyam_number,
        "applications": applications
    }), 200


@tracker_bp.route("/reset", methods=["POST"])
@jwt_required()
def reset_tracker():
    """Reset the application tracker back to default pending steps."""
    user_id = get_jwt_identity()
    db = get_db()
    
    # Deepcopy to make absolutely sure we get a fresh blueprint
    fresh_steps = copy.deepcopy(DEFAULT_STEPS)
    
    db["users"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"tracker.steps": fresh_steps}}
    )
    
    return jsonify({
        "message": "🔄 Application tracker has been reset successfully!",
        "steps": fresh_steps,
        "progressPct": 0
    }), 200
