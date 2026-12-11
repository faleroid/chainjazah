from flask import Flask
from flask_cors import CORS
from config import Config

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": [
                    "http://127.0.0.1:5173",
                    "http://localhost:5173",
                ]
            }
        },
        supports_credentials=True
    )

    # Register Blueprint
    from app.routes.auth import auth_bp
    from app.routes.certificate import certificate_bp
    from app.routes.blockchain import blockchain_bp
    from app.routes.verify import verify_bp
    from app.routes.dashboard import dashboard_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(certificate_bp)
    app.register_blueprint(blockchain_bp)
    app.register_blueprint(verify_bp)
    app.register_blueprint(dashboard_bp)

    from app.blockchain.storage import load_chain
    from app.database import init_db
    with app.app_context():
        init_db()
        app.extensions["blockchain"] = load_chain(
            app.config["CHAIN_PATH"], app.config["BLOCKCHAIN_DIFFICULTY"]
        )

    return app
