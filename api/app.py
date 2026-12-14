
import os
import datetime
import jwt
import mysql.connector

from functools import wraps
from flask import Flask, jsonify, request, g
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

JWT_SECRET = os.environ.get("JWT_SECRET")
JWT_ALGORITHM = "HS256"
TOKEN_DURATION_HOURS = 2


def get_db():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "mysql"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD")
    )


def create_token(user_id, role):
    payload = {
        "user_id": user_id,
        "role": role,
        "exp": datetime.datetime.now(datetime.timezone.utc)
        + datetime.timedelta(hours=TOKEN_DURATION_HOURS)
    }

    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def token_required(required_role=None):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization", "")

            if not auth_header.startswith("Bearer "):
                return jsonify({"message": "Token manquant"}), 401

            token = auth_header.split(" ", 1)[1]

            try:
                payload = jwt.decode(
                    token,
                    JWT_SECRET,
                    algorithms=[JWT_ALGORITHM]
                )
            except jwt.ExpiredSignatureError:
                return jsonify({"message": "Token expiré"}), 401
            except jwt.InvalidTokenError:
                return jsonify({"message": "Token invalide"}), 401

            g.user = payload

            if required_role and payload.get("role") != required_role:
                return jsonify({"message": "Accès interdit"}), 403

            return function(*args, **kwargs)

        return wrapper
    return decorator


@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "SecureCloud API fonctionne correctement"
    })


@app.route("/api")
def home():
    return jsonify({
        "project": "SecureCloud",
        "message": "Bienvenue dans notre API sécurisée"
    })


@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}

    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"message": "Nom d'utilisateur et mot de passe obligatoires"}), 400

    if len(username) < 3 or len(username) > 100:
        return jsonify({"message": "Le nom doit contenir entre 3 et 100 caractères"}), 400

    if len(password) < 12:
        return jsonify({"message": "Le mot de passe doit contenir au moins 12 caractères"}), 400

    password_hash = generate_password_hash(password)

    connection = get_db()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (%s, %s, 'user')",
            (username, password_hash)
        )
        connection.commit()

        return jsonify({"message": "Compte utilisateur créé avec succès"}), 201

    except mysql.connector.IntegrityError:
        return jsonify({"message": "Ce nom d'utilisateur existe déjà"}), 409

    finally:
        cursor.close()
        connection.close()


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"message": "Identifiants obligatoires"}), 400

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT id, username, password, role FROM users WHERE username = %s",
            (username,)
        )
        user = cursor.fetchone()

        if not user or not check_password_hash(user["password"], password):
            return jsonify({"message": "Identifiants incorrects"}), 401

        token = create_token(user["id"], user["role"])

        return jsonify({
            "message": "Connexion réussie",
            "token": token,
            "user": {
                "id": user["id"],
                "username": user["username"],
                "role": user["role"]
            }
        })

    finally:
        cursor.close()
        connection.close()


@app.route("/api/profile", methods=["GET"])
@token_required()
def profile():
    return jsonify({
        "message": "Profil accessible",
        "user_id": g.user["user_id"],
        "role": g.user["role"]
    })


@app.route("/api/admin", methods=["GET"])
@token_required(required_role="admin")
def admin():
    return jsonify({
        "message": "Bienvenue dans l'espace administrateur"
    })


if __name__ == "__main__":
    if not JWT_SECRET:
        raise RuntimeError("JWT_SECRET est obligatoire")

    app.run(host="0.0.0.0", port=5000)
