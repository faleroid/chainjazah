
from flask import Blueprint, jsonify, request, current_app

from app.routes.decorators import admin_required
from app.database import log_activity

from app.blockchain.validator import validate_chain
from app.blockchain.storage import save_chain


blockchain_bp = Blueprint(
    "blockchain",
    __name__,
    url_prefix="/api/blockchain"
)


@blockchain_bp.route("", methods=["GET"])
@admin_required
def get_blockchain():

    blockchain = current_app.extensions["blockchain"]

    validation = validate_chain(
        blockchain.chain,
        blockchain.difficulty
    )

    return jsonify({
        "success": True,
        "total_blocks": len(blockchain.chain),
        "valid": validation["valid"],
        "blocks": [
            {
                **block.to_dict(),
                "status": (
                    "VALID"
                    if not any(
                        item["index"] == block.index
                        for item in validation["invalid_blocks"]
                    )
                    else "INVALID"
                )
            }
            for block in blockchain.chain
        ]
    })


@blockchain_bp.route("/validate", methods=["POST"])
@admin_required
def validate_blockchain():

    blockchain = current_app.extensions["blockchain"]

    result = validate_chain(
        blockchain.chain,
        blockchain.difficulty
    )

    log_activity(
        request.environ.get("admin_id", None)
        or __import__("flask").session.get("admin_id"),
        "VALIDATE_CHAIN",
        "Melakukan validasi blockchain"
    )

    return jsonify({
        "success": True,
        "valid": result["valid"],
        "total_blocks": result["total_blocks"],
        "invalid_blocks": result["invalid_blocks"],
        "errors": result["errors"]
    })


@blockchain_bp.route("/tamper", methods=["POST"])
@admin_required
def tamper_blockchain():

    data = request.get_json(silent=True) or {}

    block_index = data.get("block_index")
    field = data.get("field")
    value = data.get("value")

    if not isinstance(block_index, int) or block_index <= 0:
        return jsonify({
            "success": False,
            "message": "Indeks blok tidak valid"
        }), 400

    if field not in ["nomor_ijazah", "prodi", "tanggal_lulus"]:
        return jsonify({
            "success": False,
            "message": "Field tidak diizinkan untuk simulasi"
        }), 400

    blockchain = current_app.extensions["blockchain"]

    if block_index >= len(blockchain.chain):
        return jsonify({
            "success": False,
            "message": "Blok tidak ditemukan"
        }), 404

    block = blockchain.chain[block_index]

    # Mengubah data tanpa memperbarui hash
    block.data[field] = value

    save_chain(
        blockchain,
        current_app.config["CHAIN_PATH"]
    )

    from flask import session

    log_activity(
        session["admin_id"],
        "TAMPER_BLOCK",
        f"Simulasi manipulasi pada block {block_index}"
    )

    return jsonify({
        "success": True,
        "message": "Simulasi manipulasi berhasil",
        "block_index": block_index,
        "warning": "Blockchain sekarang mengandung data yang dimanipulasi"
    })

