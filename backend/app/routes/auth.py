
from flask import Blueprint, request, session, jsonify

from app.database import get_db, log_activity
import bcrypt


auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    username = data.get("username", "").strip()
    password = data.get("password", "")

    if not username or not password:
        return jsonify({
            "success": False,
            "message": "Username dan password wajib diisi"
        }), 400

    db = get_db()

    admin = db.execute(
        "SELECT * FROM admins WHERE username = ?",
        (username,)
    ).fetchone()

    db.close()

    if not admin or not bcrypt.checkpw(
        password.encode("utf-8"),
        admin["password_hash"].encode("utf-8")
    ):
        return jsonify({
            "success": False,
            "message": "Username atau password salah"
        }), 401

    session.clear()
    session["admin_id"] = admin["id"]
    session["username"] = admin["username"]

    log_activity(
        admin["id"],
        "LOGIN",
        f"Admin {username} berhasil login"
    )

    return jsonify({
        "success": True,
        "message": "Login berhasil",
        "admin": {
            "id": admin["id"],
            "username": admin["username"]
        }
    })


@auth_bp.route("/logout", methods=["POST"])
def logout():
    admin_id = session.get("admin_id")

    if admin_id:
        log_activity(
            admin_id,
            "LOGOUT",
            "Admin berhasil logout"
        )

    session.clear()

    return jsonify({
        "success": True,
        "message": "Logout berhasil"
    })


@auth_bp.route("/me", methods=["GET"])
def me():
    if "admin_id" not in session:
        return jsonify({
            "authenticated": False
        }), 401

    return jsonify({
        "authenticated": True,
        "admin": {
            "id": session["admin_id"],
            "username": session["username"]
        }
    })

