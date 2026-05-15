"""
Document Routes — Upload, list, and remove documents.
Files stored on disk under /uploads/<user_id>/. Metadata in MongoDB.
"""

from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from bson import ObjectId
from werkzeug.utils import secure_filename
from datetime import datetime
import os

documents_bp = Blueprint("documents", __name__)

ALLOWED_EXTENSIONS = {"pdf", "jpg", "jpeg", "png"}
VALID_DOC_IDS = ["aadhaar", "pan", "udyam", "project_report",
                 "bank_statement", "passport_photo", "address_proof"]
DOC_LABELS = {
    "aadhaar": "Aadhaar Card", "pan": "PAN Card",
    "udyam": "Udyam Certificate", "project_report": "Project Report",
    "bank_statement": "Bank Statement (6m)", "passport_photo": "Passport Photo",
    "address_proof": "Address Proof (Business)"
}

def get_db():
    return current_app.config["MONGO_DB"]

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@documents_bp.route("/upload", methods=["POST"])
@jwt_required()
def upload_document():
    user_id = get_jwt_identity()
    db = get_db()
    doc_type = request.form.get("doc_type", "").strip()
    if doc_type not in VALID_DOC_IDS:
        return jsonify({"error": f"Invalid doc type. Valid: {VALID_DOC_IDS}"}), 400
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400
    file = request.files["file"]
    if file.filename == "" or not allowed_file(file.filename):
        return jsonify({"error": "Invalid file. Allowed: PDF, JPG, PNG"}), 400

    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if user and user.get("documents", {}).get(doc_type):
        return jsonify({"error": f"{DOC_LABELS.get(doc_type)} already uploaded. Remove first."}), 409

    upload_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "uploads", user_id)
    os.makedirs(upload_dir, exist_ok=True)
    filename = secure_filename(f"{doc_type}_{file.filename}")
    filepath = os.path.join(upload_dir, filename)
    file.save(filepath)

    doc_meta = {"filename": filename, "originalName": file.filename,
                "size": os.path.getsize(filepath), "uploadedAt": datetime.utcnow().isoformat(),
                "path": f"/uploads/{user_id}/{filename}"}
    db["users"].update_one({"_id": ObjectId(user_id)}, {"$set": {f"documents.{doc_type}": doc_meta}})

    return jsonify({"message": f"{DOC_LABELS.get(doc_type)} uploaded!", "document": {"docId": doc_type, **doc_meta}}), 201

@documents_bp.route("/", methods=["GET"])
@jwt_required()
def list_documents():
    user_id = get_jwt_identity()
    db = get_db()
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        return jsonify({"error": "User not found"}), 404

    documents = user.get("documents", {})
    checklist = []
    uploaded_count = 0
    for doc_id in VALID_DOC_IDS:
        doc_data = documents.get(doc_id)
        is_uploaded = doc_data is not None
        if is_uploaded: uploaded_count += 1
        checklist.append({"docId": doc_id, "label": DOC_LABELS.get(doc_id), "uploaded": is_uploaded, "data": doc_data})

    return jsonify({"documents": checklist, "uploadedCount": uploaded_count,
                    "totalCount": len(VALID_DOC_IDS), "completionPct": round((uploaded_count / len(VALID_DOC_IDS)) * 100)}), 200

@documents_bp.route("/<doc_type>", methods=["DELETE"])
@jwt_required()
def remove_document(doc_type):
    user_id = get_jwt_identity()
    db = get_db()
    if doc_type not in VALID_DOC_IDS:
        return jsonify({"error": "Invalid document type"}), 400
    user = db["users"].find_one({"_id": ObjectId(user_id)})
    if not user or not user.get("documents", {}).get(doc_type):
        return jsonify({"error": "Document not found"}), 404

    doc_data = user["documents"][doc_type]
    try:
        upload_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "uploads", user_id)
        fp = os.path.join(upload_dir, doc_data["filename"])
        if os.path.exists(fp): os.remove(fp)
    except Exception:
        pass
    db["users"].update_one({"_id": ObjectId(user_id)}, {"$set": {f"documents.{doc_type}": None}})
    return jsonify({"message": f"{DOC_LABELS.get(doc_type)} removed", "docId": doc_type}), 200
