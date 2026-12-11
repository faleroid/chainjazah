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
    app.register_blueprint(auth_bp)

    return app
