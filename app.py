from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
from pymongo import MongoClient
import os

load_dotenv()

# ═══════════════ APP INIT ═══════════════
app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5MB max upload

jwt = JWTManager(app)

# ═══════════════ MONGODB CONNECTION ═══════════════
client = MongoClient(os.getenv("MONGO_URI"))
db = client["msmeos"]

# Make db accessible to blueprints via app config
app.config["MONGO_DB"] = db

# ═══════════════ REGISTER BLUEPRINTS ═══════════════
from routes.auth import auth_bp
from routes.profile import profile_bp
from routes.schemes import schemes_bp
from routes.documents import documents_bp
from routes.tracker import tracker_bp
from routes.cibil import cibil_bp
from routes.chatbot import chatbot_bp
from routes.voicebot import voicebot_bp

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(profile_bp, url_prefix="/api/profile")
app.register_blueprint(schemes_bp, url_prefix="/api/schemes")
app.register_blueprint(documents_bp, url_prefix="/api/documents")
app.register_blueprint(tracker_bp, url_prefix="/api/tracker")
app.register_blueprint(cibil_bp, url_prefix="/api/cibil")
app.register_blueprint(chatbot_bp, url_prefix="/api/chatbot")
app.register_blueprint(voicebot_bp, url_prefix="/api/voicebot")

# ═══════════════ HEALTH CHECK ═══════════════
@app.route("/")
def home():
    return jsonify({
        "status": "running",
        "message": "MSME OS Backend API v1.0",
        "endpoints": {
            "auth": "/api/auth",
            "profile": "/api/profile",
            "schemes": "/api/schemes",
            "documents": "/api/documents",
            "tracker": "/api/tracker",
            "cibil": "/api/cibil",
            "chatbot": "/api/chatbot"
        }
    })

# ═══════════════ SERVE UPLOADED FILES ═══════════════
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/uploads/<path:filename>")
def serve_upload(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

# ═══════════════ ERROR HANDLERS ═══════════════
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(413)
def too_large(e):
    return jsonify({"error": "File too large. Max 5MB allowed."}), 413

@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)