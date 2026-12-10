
import os

from flask import Flask

from config import Config

from app.database import init_db

from app.blockchain.chain import Blockchain
from app.blockchain.storage import load_chain

from app.security.signature import generate_key_pair
from app.security.encryption import generate_aes_key

from app.routes.auth import auth_bp
from app.routes.certificate import certificate_bp
from app.routes.verify import verify_bp
from app.routes.blockchain import blockchain_bp


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    # Buat direktori yang dibutuhkan
    os.makedirs(
        app.config["CERTIFICATE_FOLDER"],
        exist_ok=True
    )

    os.makedirs(
        app.config["KEY_FOLDER"],
        exist_ok=True
    )

    os.makedirs(
        os.path.dirname(app.config["DATABASE_PATH"]),
        exist_ok=True
    )

    # Inisialisasi database
    with app.app_context():
        init_db()

    # Generate RSA key jika belum tersedia
    if not os.path.exists(app.config["PRIVATE_KEY_PATH"]):
        generate_key_pair(
            str(app.config["PRIVATE_KEY_PATH"]),
            str(app.config["PUBLIC_KEY_PATH"])
        )

    # Generate AES key jika belum tersedia
    if not os.path.exists(app.config["AES_KEY_PATH"]):
        aes_key = generate_aes_key()

        with open(app.config["AES_KEY_PATH"], "wb") as file:
            file.write(aes_key)

    # Load blockchain
    blockchain = load_chain(
        app.config["CHAIN_PATH"],
        app.config["BLOCKCHAIN_DIFFICULTY"]
    )

    app.extensions["blockchain"] = blockchain

    # Register blueprint
    app.register_blueprint(auth_bp)
    app.register_blueprint(certificate_bp)
    app.register_blueprint(verify_bp)
    app.register_blueprint(blockchain_bp)

    @app.route("/")
    def index():
        return {
            "name": "ChainIjazah API",
            "version": "1.0.0",
            "status": "running"
        }

    return app
