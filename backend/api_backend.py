from flask import Blueprint, request, jsonify, make_response
import jwt
import datetime
import os
import secrets

# Ephemeral only for local demo; set JWT_SECRET in deployment.
JWT_SECRET = os.getenv('JWT_SECRET') or secrets.token_urlsafe(32)

api_bp = Blueprint("api", __name__)

@api_bp.route("/auth/login", methods=["POST", "OPTIONS"])
def login():
    # Réponse au preflight CORS
    if request.method == "OPTIONS":
        response = make_response("", 204)
        response.headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
        return response

    data = request.get_json(silent=True)
    
    if not data:
        return jsonify({"message": "No JSON body"}), 400

    email = data.get("email", "").strip()
    password = data.get("password", "")

    # Dictionnaire des utilisateurs
    users = {
        "marie.env@smartcity.demo": ("Marie Dubois", "env"),
        "paul.elu@smartcity.demo": ("Paul Martin", "elected"),
        "citoyen@smartcity.demo": ("Citoyen", "citizen")
    }

    # Vérification email + password
    if email in users and password == "demo":
        token = jwt.encode(
            {
                "email": email,
                "role": "DEMO",
                "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
            },
            JWT_SECRET,
            algorithm="HS256"
        )

        response = jsonify({
            "token": token,
            "user": {
                "email": email,
                "name": users[email][0],
                "persona": users[email][1],
                "role": "DEMO"
            }
        })
        return response, 200

    return jsonify({"message": "Invalid credentials"}), 401