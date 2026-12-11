
import os
import uuid

from flask import (
    Blueprint, request, jsonify,
    current_app, session
)

from werkzeug.utils import secure_filename

from app.routes.decorators import admin_required
from app.database import log_activity

from app.security.hashing import calculate_file_hash

from app.security.signature import (
    load_private_key,
    sign_hash
)

from app.security.encryption import (
    encrypt_data
)

from app.blockchain.storage import save_chain


certificate_bp = Blueprint(
    "certificate",
    __name__,
    url_prefix="/api/certificates"
)


def allowed_pdf(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() == "pdf"
    )


@certificate_bp.route("", methods=["GET"])
@admin_required
def list_certificates():
    blockchain = current_app.extensions["blockchain"]
    certificates = []
    for block in blockchain.chain:
        data = block.data
        if block.index == 0 or "nomor_ijazah" not in data:
            continue
        certificates.append({
            "nomor_ijazah": data["nomor_ijazah"],
            "prodi": data.get("prodi"),
            "tanggal_lulus": data.get("tanggal_lulus"),
            "block_index": block.index,
            "block_hash": block.hash,
            "timestamp": block.timestamp,
        })
    return jsonify({"success": True, "certificates": certificates})


@certificate_bp.route("", methods=["POST"])
@admin_required
def issue_certificate():

    required_fields = [
        "nama",
        "nim",
        "prodi",
        "tanggal_lulus",
        "nomor_ijazah"
    ]

    for field in required_fields:
        if not request.form.get(field, "").strip():
            return jsonify({
                "success": False,
                "message": f"Field {field} wajib diisi"
            }), 400

    uploaded_file = request.files.get("file")

    if not uploaded_file or not uploaded_file.filename:
        return jsonify({
            "success": False,
            "message": "File ijazah wajib diunggah"
        }), 400

    if not allowed_pdf(uploaded_file.filename):
        return jsonify({
            "success": False,
            "message": "Format file harus PDF"
        }), 400

    # Validasi signature file PDF
    file_header = uploaded_file.stream.read(5)
    uploaded_file.stream.seek(0)

    if file_header != b"%PDF-":
        return jsonify({
            "success": False,
            "message": "File bukan PDF yang valid"
        }), 400

    config = current_app.config

    # Membuat nama file unik
    filename = f"{uuid.uuid4().hex}.pdf"

    file_path = os.path.join(
        config["CERTIFICATE_FOLDER"],
        filename
    )

    uploaded_file.save(file_path)

    try:
        # 1. Hash dokumen
        document_hash = calculate_file_hash(file_path)

        # 2. Enkripsi identitas
        with open(config["AES_KEY_PATH"], "rb") as key_file:
            aes_key = key_file.read()

        encrypted_identity = encrypt_data(
            {
                "nama": request.form["nama"].strip(),
                "nim": request.form["nim"].strip()
            },
            aes_key
        )

        # 3. Digital signature
        private_key = load_private_key(
            config["PRIVATE_KEY_PATH"]
        )

        signature = sign_hash(
            document_hash,
            private_key
        )

        # 4. Membuat data blok
        certificate_data = {
            "nomor_ijazah": request.form["nomor_ijazah"].strip(),
            "doc_hash": document_hash,
            "signature": signature,
            "identitas_terenkripsi": encrypted_identity,
            "prodi": request.form["prodi"].strip(),
            "tanggal_lulus": request.form["tanggal_lulus"].strip(),
            "penerbit": "ChainIjazah",
            "filename": filename
        }

        # 5. Tambahkan blok
        blockchain = current_app.extensions["blockchain"]

        new_block = blockchain.add_block(certificate_data)

        # 6. Simpan blockchain
        save_chain(
            blockchain,
            config["CHAIN_PATH"]
        )

        # 7. Catat aktivitas
        log_activity(
            session["admin_id"],
            "ISSUE_CERTIFICATE",
            f"Menerbitkan {certificate_data['nomor_ijazah']}"
        )

        return jsonify({
            "success": True,
            "message": "Ijazah berhasil diterbitkan",
            "certificate": {
                "nomor_ijazah": certificate_data["nomor_ijazah"],
                "document_hash": document_hash,
                "block_index": new_block.index,
                "block_hash": new_block.hash,
                "previous_hash": new_block.previous_hash
            }
        }), 201

    except Exception:
        # Jangan meninggalkan file PDF yatim jika penerbitan gagal.
        if os.path.exists(file_path):
            os.remove(file_path)

        current_app.logger.exception(
            "Gagal menerbitkan ijazah"
        )

        return jsonify({
            "success": False,
            "message": "Terjadi kesalahan saat menerbitkan ijazah"
        }), 500

