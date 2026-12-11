
import os
import json
import base64

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def generate_aes_key():
    """
    Membuat AES-256 key (32 bytes).
    """
    return AESGCM.generate_key(bit_length=256)


def encrypt_data(data, key):
    """
    Mengenkripsi dictionary menggunakan AES-256-GCM.
    """

    aes = AESGCM(key)

    nonce = os.urandom(12)

    plaintext = json.dumps(
        data,
        sort_keys=True
    ).encode("utf-8")

    ciphertext = aes.encrypt(
        nonce,
        plaintext,
        None
    )

    # Gabungkan nonce dan ciphertext
    encrypted_data = nonce + ciphertext

    return base64.b64encode(
        encrypted_data
    ).decode("utf-8")


def decrypt_data(encrypted_data, key):
    """
    Mendekripsi data AES-256-GCM.
    """

    raw_data = base64.b64decode(encrypted_data)

    nonce = raw_data[:12]
    ciphertext = raw_data[12:]

    aes = AESGCM(key)

    plaintext = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    return json.loads(plaintext.decode("utf-8"))
