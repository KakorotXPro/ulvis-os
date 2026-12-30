
import secrets
import hashlib

class ULVISSecurity:

    def __init__(self):
        self.system_name = "ULVIS Security Center"

    def generate_token(self):
        return secrets.token_hex(16)

    def hash_text(self, text):
        return hashlib.sha256(
            text.encode("utf-8")
        ).hexdigest()

    def status(self):
        print("ULVIS SECURITY CENTER")
        print("Security module: ACTIVE")
        print("Secure token generation: READY")
        print("SHA-256 hashing: READY")


if __name__ == "__main__":
    security = ULVISSecurity()
    security.status()
