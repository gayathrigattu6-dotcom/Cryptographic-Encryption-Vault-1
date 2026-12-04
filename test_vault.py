
import tempfile
from pathlib import Path

from vault import encrypt_directory, decrypt_directory

def test_encryption_and_decryption():
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)

        original = root / "original"
        encrypted = root / "encrypted"
        restored = root / "restored"

        original.mkdir()

        sample = original / "sample.txt"
        sample.write_text(
            "Cryptographic Encryption Vault Test",
            encoding="utf-8"
        )

        password = "TestPassphrase2026!"

        encrypt_directory(original, encrypted, password)

        encrypted_file = encrypted / "sample.txt.vault"
        assert encrypted_file.exists()

        decrypt_directory(encrypted, restored, password)

        restored_file = restored / "sample.txt"

        assert restored_file.exists()
        assert restored_file.read_text(
            encoding="utf-8"
        ) == sample.read_text(encoding="utf-8")

        print("TEST PASSED")
        print("Encryption successful")
        print("Decryption successful")
        print("Original and restored contents match")


if __name__ == "__main__":
    test_encryption_and_decryption()
