import pytest
from cryptography.exceptions import InvalidTag

from app.security.signature import (
    generate_key_pair,
    load_private_key,
    load_public_key,
    sign_hash,
    verify_signature
)

from app.security.encryption import (
    generate_aes_key,
    encrypt_data,
    decrypt_data
)


def test_rsa_signature(tmp_path):
    private_path = tmp_path / "private.pem"
    public_path = tmp_path / "public.pem"

    generate_key_pair(
        str(private_path),
        str(public_path)
    )

    private_key = load_private_key(str(private_path))
    public_key = load_public_key(str(public_path))

    document_hash = "a" * 64

    signature = sign_hash(
        document_hash,
        private_key
    )

    assert verify_signature(
        document_hash,
        signature,
        public_key
    )


def test_invalid_signature(tmp_path):
    private_path = tmp_path / "private.pem"
    public_path = tmp_path / "public.pem"

    generate_key_pair(
        str(private_path),
        str(public_path)
    )

    private_key = load_private_key(str(private_path))
    public_key = load_public_key(str(public_path))

    document_hash = "a" * 64
    signature = sign_hash(document_hash, private_key)

    modified_hash = "b" * 64

    assert not verify_signature(
        modified_hash,
        signature,
        public_key
    )


def test_aes_encryption_decryption():
    key = generate_aes_key()

    original_data = {
        "nama": "Andi Saputra",
        "nim": "H1D024001"
    }

    encrypted = encrypt_data(original_data, key)
    decrypted = decrypt_data(encrypted, key)

    assert decrypted == original_data


def test_aes_wrong_key():
    key = generate_aes_key()
    wrong_key = generate_aes_key()

    original_data = {
        "nama": "Andi Saputra",
        "nim": "H1D024001"
    }

    encrypted = encrypt_data(original_data, key)

    with pytest.raises(InvalidTag):
        decrypt_data(encrypted, wrong_key)
