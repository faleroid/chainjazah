
from flask import Blueprint, request, jsonify, current_app

from app.security.hashing import calculate_file_hash
from app.security.signature import (
    load_public_key,
    verify_signature
)

from app.security.encryption import decrypt_data


verify_bp = Blueprint(
    "verify",
    __name__,
    url_prefix="/api"
)


@verify_bp.route("/verify", methods=["POST"])
def verify_certificate():

    uploaded_file = request.files.get("file")

    if not uploaded_file or not uploaded_file.filename:
        return jsonify({
            "success": False,
            "status": "TIDAK VALID",
            "reason": "File ijazah tidak ditemukan"
        }), 400

    if not uploaded_file.filename.lower().endswith(".pdf"):
        return jsonify({
            "success": False,
            "status": "TIDAK VALID",
            "reason": "Format file harus PDF"
        }), 400

    # Periksa header PDF
    header = uploaded_file.stream.read(5)
    uploaded_file.stream.seek(0)

    if header != b"%PDF-":
        return jsonify({
            "success": False,
            "status": "TIDAK VALID",
            "reason": "File PDF tidak valid"
        }), 400

    import tempfile
    import os

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".pdf",
            delete=False
        ) as temp_file:
            uploaded_file.save(temp_file)
            temp_path = temp_file.name

        document_hash = calculate_file_hash(temp_path)

        blockchain = current_app.extensions["blockchain"]

        # Pastikan chain tidak sedang dimanipulasi
        validation = blockchain.is_chain_valid()

        if not validation:
            return jsonify({
                "success": False,
                "status": "TIDAK VALID",
                "reason": "Integritas blockchain terganggu"
            }), 409

        matching_block = None

        for block in blockchain.chain:
            if block.index == 0:
                continue

            if block.data.get("doc_hash") == document_hash:
                matching_block = block
                break

        if matching_block is None:
            return jsonify({
                "success": False,
                "status": "TIDAK VALID",
                "reason": "Hash dokumen tidak ditemukan dalam blockchain"
            }), 404

        # Verifikasi tanda tangan RSA
        public_key = load_public_key(
            current_app.config["PUBLIC_KEY_PATH"]
        )

        signature_valid = verify_signature(
            document_hash,
            matching_block.data["signature"],
            public_key
        )

        if not signature_valid:
            return jsonify({
                "success": False,
                "status": "TIDAK VALID",
                "reason": "Tanda tangan digital tidak valid"
            }), 400

        # Dekripsi identitas
        with open(
            current_app.config["AES_KEY_PATH"],
            "rb"
        ) as key_file:
            aes_key = key_file.read()

        identity = decrypt_data(
            matching_block.data["identitas_terenkripsi"],
            aes_key
        )

        return jsonify({
            "success": True,
            "status": "ASLI",
            "message": "Ijazah berhasil diverifikasi",
            "certificate": {
                "nomor_ijazah": matching_block.data["nomor_ijazah"],
                "nama": identity["nama"],
                "nim": identity["nim"],
                "prodi": matching_block.data["prodi"],
                "tanggal_lulus": matching_block.data["tanggal_lulus"],
                "block_index": matching_block.index,
                "block_hash": matching_block.hash
            }
        }), 200

    except Exception:
        current_app.logger.exception(
            "Gagal melakukan verifikasi"
        )

        return jsonify({
            "success": False,
            "status": "TIDAK VALID",
            "reason": "Terjadi kesalahan saat verifikasi"
        }), 500

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

