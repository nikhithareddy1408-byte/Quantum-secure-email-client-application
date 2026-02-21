# pqc_fallback.py
# lightweight copy of qcrypto.pq for backwards compatibility
import os
import base64
import hashlib
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives import serialization

def b64encode(data: bytes) -> str:
    return base64.b64encode(bytes(data)).decode("utf-8")

def b64decode(data):
    if isinstance(data, bytes):
        try:
            return base64.b64decode(data, validate=True)
        except Exception:
            return bytes(data)
    if isinstance(data, str):
        return base64.b64decode(data)
    raise TypeError("Input must be str or bytes")

class PQC:
    KEM_ALG = "FALLBACK"
    SIG_ALG = "ED25519"

    @staticmethod
    def kem_generate():
        key = os.urandom(32)
        return b64encode(key), b64encode(key)

    @staticmethod
    def kem_encapsulate(public_key_b64: str):
        pub_bytes = b64decode(public_key_b64)
        ct = os.urandom(32)
        ss = hashlib.sha256(ct + pub_bytes).digest()
        return b64encode(ct), b64encode(ss)

    @staticmethod
    def kem_decapsulate(secret_key_b64: str, ciphertext_b64: str):
        sk = b64decode(secret_key_b64)
        ct = b64decode(ciphertext_b64)
        ss = hashlib.sha256(ct + sk).digest()
        return b64encode(ss)

    @staticmethod
    def sig_generate():
        priv = ed25519.Ed25519PrivateKey.generate()
        pub = priv.public_key()
        priv_bytes = priv.private_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PrivateFormat.Raw,
            encryption_algorithm=serialization.NoEncryption()
        )
        pub_bytes = pub.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        )
        return b64encode(pub_bytes), b64encode(priv_bytes)

    @staticmethod
    def sig_sign(secret_key_b64: str, message: bytes):
        priv = ed25519.Ed25519PrivateKey.from_private_bytes(b64decode(secret_key_b64))
        sig = priv.sign(message)
        return b64encode(sig)

    @staticmethod
    def sig_verify(public_key_b64: str, message: bytes, signature_b64: str) -> bool:
        try:
            pub = ed25519.Ed25519PublicKey.from_public_bytes(b64decode(public_key_b64))
            pub.verify(b64decode(signature_b64), message)
            return True
        except Exception:
            return False
