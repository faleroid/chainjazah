from flask import Blueprint, current_app, jsonify

from app.database import get_db
from app.routes.decorators import admin_required
from app.blockchain.validator import validate_chain


dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/api/dashboard")


@dashboard_bp.route("/summary", methods=["GET"])
@admin_required
def summary():
    blockchain = current_app.extensions["blockchain"]
    certificates = [
        block for block in blockchain.chain
        if block.index > 0 and "nomor_ijazah" in block.data
    ]
    validation = validate_chain(blockchain.chain, blockchain.difficulty)

    db = get_db()
    activities = db.execute(
        """SELECT action, description, created_at
           FROM activity_logs ORDER BY id DESC LIMIT 5"""
    ).fetchall()
    db.close()

    return jsonify({
        "success": True,
        "total_certificates": len(certificates),
        "total_blocks": len(blockchain.chain),
        "blockchain_valid": validation["valid"],
        "recent_activities": [dict(row) for row in activities],
    })
