
from functools import wraps
from flask import session, jsonify


def admin_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "admin_id" not in session:
            return jsonify({
                "success": False,
                "message": "Akses ditolak. Silakan login."
            }), 401

        return function(*args, **kwargs)

    return wrapper
