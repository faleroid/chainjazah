
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-secret-change-this")
    DATABASE_PATH = BASE_DIR / "database" / "chainijazah.db"
    CHAIN_PATH = BASE_DIR / "database" / "chain.json"
    CERTIFICATE_FOLDER = BASE_DIR / "storage" / "certificates"
    KEY_FOLDER = BASE_DIR / "storage" / "keys"
    PRIVATE_KEY_PATH = KEY_FOLDER / "private.pem"
    PUBLIC_KEY_PATH = KEY_FOLDER / "public.pem"
    AES_KEY_PATH = KEY_FOLDER / "aes.key"
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
    ALLOWED_EXTENSIONS = {"pdf"}
    BLOCKCHAIN_DIFFICULTY = 2
    SESSION_COOKIE_NAME = "session"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False
    SESSION_COOKIE_PATH = "/"
