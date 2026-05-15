"""
Chatbot Routes — AI Assistant interactions with contextual fallback engine.
"""

from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from bson import ObjectId

chatbot_bp = Blueprint("chatbot", __name__)


def get_db():
    return current_app.config["MONGO_DB"]


# Extensive keyword dictionary for local fallback
KEYWORD_RESPONSES = [
    {
        "keywords": ["best scheme", "scheme for me", "which scheme", "suggest scheme", "recommend"],
        "reply": "Based on what I know, if you're looking for a new business setup, **PMEGP** is excellent. If you need a smaller working capital loan without collateral, **MUDRA** is a great choice. Should I guide you through the PMEGP application?"
    },
    {
        "keywords": ["loan eligibility", "eligible for loan", "get loan"],
        "reply": "Loan eligibility usually depends on your business stage, CIBIL score, and document completeness. If your CIBIL is 700+ and you have a Udyam certificate, you're likely eligible for a MUDRA loan. Would you like me to check your profile completeness?"
    },
    {
        "keywords": ["apply for pmegp", "pmegp application", "how to get pmegp"],
        "reply": "To apply for PMEGP, you need to submit a Detailed Project Report (DPR) online on the KVIC e-portal. You'll need Aadhaar, PAN, and project details. Would you like a step-by-step walkthrough?"
    },
    {
        "keywords": ["documents needed", "required documents", "what documents"],
        "reply": "The standard documents required for most MSME schemes are: \n1. Aadhaar Card\n2. PAN Card\n3. Udyam Registration Certificate\n4. 6 Months Bank Statement\n5. Project Report (for larger loans). \nYou can check your specific checklist in the Tracker tab!"
    },
    {
        "keywords": ["udyam", "msme certificate", "register msme"],
        "reply": "Udyam Registration is the official MSME registration in India. It's mandatory for almost all government schemes and it's completely free. You can register on udyamregistration.gov.in. Have you completed this step?"
    },
    {
        "keywords": ["mudra", "shishu", "kishor", "tarun"],
        "reply": "MUDRA loans offer up to ₹10 Lakhs without collateral. \n- Shishu: Up to ₹50K \n- Kishor: ₹50K to ₹5L \n- Tarun: ₹5L to ₹10L. \nYou apply for this directly at your bank."
    },
    {
        "keywords": ["hi", "hello", "hey", "namaste"],
        "reply": "Namaste! 🙏 I'm your MSME AI Assistant. Tell me about your business and I'll find the best government schemes for you!"
    }
]


@chatbot_bp.route("/message", methods=["POST"])
@jwt_required()
def send_message():
    """Process a chat message and return an AI response."""
    user_id = get_jwt_identity()
    data = request.get_json()
    db = get_db()
    
    msg_text = data.get("message", "").strip().lower()
    if not msg_text:
        return jsonify({"error": "Message is empty"}), 400

    # Log interaction for engagement scoring
    db["users"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"engagement.hasChatInteraction": True}}
    )

    # Contextual Local Engine (Rule-based matching)
    reply = "I'm still learning! While I might not have a specific answer for that yet, you can try asking about 'PMEGP', 'MUDRA', or 'Documents needed'."
    
    # Simple keyword search
    for item in KEYWORD_RESPONSES:
        if any(kw in msg_text for kw in item["keywords"]):
            reply = item["reply"]
            break

    # If the user asks about their own profile, give a contextual answer
    if "my profile" in msg_text or "my score" in msg_text or "my cibil" in msg_text:
        user = db["users"].find_one({"_id": ObjectId(user_id)})
        score = user.get("cibilScore", 300)
        industry = user.get("profile", {}).get("industry", "not set yet")
        reply = f"Your current simulated CIBIL score is **{score}**, and your industry is marked as **{industry}**. Uploading more documents will increase your score!"

    return jsonify({"reply": reply}), 200
