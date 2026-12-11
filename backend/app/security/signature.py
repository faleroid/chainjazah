
import os

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.exceptions import InvalidSignature


def generate_key_pair(private_key_path, public_key_path):
    """
    Membuat pasangan RSA private key dan public key.
    """

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    public_key = private_key.public_key()

    # Simpan private key
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    os.makedirs(os.path.dirname(private_key_path), exist_ok=True)
    os.makedirs(os.path.dirname(public_key_path), exist_ok=True)

    with open(private_key_path, "wb") as file:
        file.write(private_pem)

    # Simpan public key
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    with open(public_key_path, "wb") as file:
        file.write(public_pem)


def load_private_key(private_key_path):
    with open(private_key_path, "rb") as file:
        return serialization.load_pem_private_key(
            file.read(),
            password=None
        )


def load_public_key(public_key_path):
    with open(public_key_path, "rb") as file:
        return serialization.load_pem_public_key(
            file.read()
        )


def sign_hash(document_hash, private_key):
    """
    Menandatangani hash dokumen menggunakan RSA-PSS.
    """

    signature = private_key.sign(
        bytes.fromhex(document_hash),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    return signature.hex()


def verify_signature(document_hash, signature_hex, public_key):
    """
    Memverifikasi tanda tangan digital.
    """

    try:
        public_key.verify(
            bytes.fromhex(signature_hex),
            bytes.fromhex(document_hash),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        return True

    except (InvalidSignature, ValueError, TypeError):
        return False
