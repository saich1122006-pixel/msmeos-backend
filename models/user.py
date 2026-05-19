"""
User Model — MongoDB Schema Definition for MSME OS
Defines the user document structure and validation helpers.
"""


def user_schema(name, email, password_hash, business_type="", phone=""):
    """Create a new user document for MongoDB insertion."""
    return {
        "name": name,
        "email": email,
        "phone": phone,
        "password": password_hash,
        "businessType": business_type,
        "photoURL": "",
        # Business profile fields (filled via Smart Finder)
        "profile": {
            "industry": "",
            "stage": "",
            "funding": "",
            "state": ""
        },
        # Udyam registration status
        "udyamRegistered": False,
        "udyamNumber": "",
        "udyamPhone": "",
        # Documents tracking
        "documents": {
            "aadhaar": None,
            "pan": None,
            "udyam": None,
            "project_report": None,
            "bank_statement": None,
            "passport_photo": None,
            "address_proof": None
        },
        # Application tracker state
        "tracker": {
            "steps": [
                {"id": "udyam_registration", "label": "Udyam Registration", "desc": "MSME Certificate obtained", "status": "pending"},
                {"id": "gst_registration", "label": "GST Registration", "desc": "GST Number active", "status": "pending"},
                {"id": "documents_upload", "label": "Documents Upload", "desc": "Project report, bank statements missing", "status": "pending"},
                {"id": "bank_verification", "label": "Bank Verification", "desc": "Bank statement needs update", "status": "pending"},
                {"id": "scheme_application", "label": "Scheme Application", "desc": "PMEGP/MUDRA not yet applied", "status": "pending"},
                {"id": "final_submission", "label": "Final Submission", "desc": "Submit to bank / portal", "status": "pending"}
            ]
        },
        # CIBIL score (auto-calculated)
        "cibilScore": 300,
        # Engagement tracking
        "engagement": {
            "hasUsedFinder": False,
            "hasChatInteraction": False,
            "hasCheckedPayment": False
        },
        # Timestamps
        "createdAt": None,  # Set by route
        "lastLogin": None   # Set by route
    }


def user_response(user):
    """Serialize a user document for API response (excludes password)."""
    user["_id"] = str(user["_id"])
    user.pop("password", None)
    return user
