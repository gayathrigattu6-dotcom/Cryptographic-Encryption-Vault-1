
import os
import argparse
import getpass
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64

MAGIC = b"VAULT01"
SALT_SIZE = 16
ITERATIONS = 600000


def generate_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS,
    )
    return base64.urlsafe_b64encode(
        kdf.derive(password.encode("utf-8"))
    )


def encrypt_directory(source, destination, password):
    source = Path(source).resolve()
    destination = Path(destination).resolve()

    if not source.is_dir():
        raise ValueError("Source directory does not exist.")

    if destination == source or source in destination.parents:
        raise ValueError("Choose a separate output directory.")

    count = 0

    for file_path in source.rglob("*"):
        if not file_path.is_file() or file_path.is_symlink():
            continue

        relative = file_path.relative_to(source)
        output_file = destination / (str(relative) + ".vault")

        if output_file.exists():
            print("Skipped existing:", relative)
            continue

        salt = os.urandom(SALT_SIZE)
        key = generate_key(password, salt)
        fernet = Fernet(key)

        data = file_path.read_bytes()
        encrypted = fernet.encrypt(data)

        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_bytes(MAGIC + salt + encrypted)

        print("Encrypted:", relative)
        count += 1

    print("Encryption completed. Files:", count)


def decrypt_directory(source, destination, password):
    source = Path(source).resolve()
    destination = Path(destination).resolve()

    if not source.is_dir():
        raise ValueError("Encrypted directory does not exist.")

    if destination == source or source in destination.parents:
        raise ValueError("Choose a separate output directory.")

    count = 0

    for file_path in source.rglob("*.vault"):
        if not file_path.is_file() or file_path.is_symlink():
            continue

        content = file_path.read_bytes()

        if not content.startswith(MAGIC):
            print("Skipped invalid file:", file_path.name)
            continue

        salt_start = len(MAGIC)
        salt = content[salt_start:salt_start + SALT_SIZE]
        encrypted = content[salt_start + SALT_SIZE:]

        key = generate_key(password, salt)

        try:
            decrypted = Fernet(key).decrypt(encrypted)
        except InvalidToken:
            print("Decryption failed:", file_path.name)
            continue

        relative = file_path.relative_to(source)
        original_name = str(relative)[:-len(".vault")]
        output_file = destination / original_name

        if output_file.exists():
            print("Skipped existing:", original_name)
            continue

        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_bytes(decrypted)

        print("Decrypted:", original_name)
        count += 1

    print("Restoration completed. Files:", count)


def main():
    parser = argparse.ArgumentParser(
        description="Secure Multi-File Encryption Vault"
    )

    parser.add_argument(
        "mode", choices=["encrypt", "decrypt"]
    )
    parser.add_argument("source")
    parser.add_argument("destination")

    args = parser.parse_args()
    password = getpass.getpass("Enter master passphrase: ")

    if len(password) < 12:
        print("Use a passphrase of at least 12 characters.")
        return

    if args.mode == "encrypt":
        encrypt_directory(
            args.source, args.destination, password
        )
    else:
        decrypt_directory(
            args.source, args.destination, password
        )


if __name__ == "__main__":
    main()
