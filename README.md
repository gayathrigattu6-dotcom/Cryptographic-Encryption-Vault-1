# Cryptographic-Encryption-Vault-1
Secure Multi-File Directory Encryption and Decryption Tool using Python

# Cryptographic Encryption Vault

## 1. Project Overview

Cryptographic Encryption Vault is a Python-based
application designed to securely encrypt and decrypt
multiple files inside a directory.

It uses Fernet symmetric encryption from the
Python Cryptography library.

## 2. Objectives

- Secure multiple files using encryption.
- Support directory scanning.
- Protect files using a master passphrase.
- Restore encrypted files using the correct passphrase.
- Maintain original files without modification.

## 3. Technologies Used

- Python 3
- Cryptography Library
- Fernet Encryption
- PBKDF2 Key Derivation
- SHA-256

## 4. Features

1. Multi-file directory encryption.
2. Password-based key generation.
3. Secure encrypted file storage.
4. File decryption and restoration.
5. Error handling for incorrect passwords.

## 5. Project Structure

Cryptographic-Encryption-Vault/
|
|-- vault.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|-- screenshots/

## 6. Installation

Install Python 3.

Install dependencies:

pip install -r requirements.txt

## 7. Usage

Encryption:

python vault.py encrypt input_folder encrypted_folder

Decryption:

python vault.py decrypt encrypted_folder restored_folder

Enter the same master passphrase when prompted.

## 8. Security Notes

- Use a strong master passphrase.
- Keep the passphrase private.
- Never upload passwords or secret keys.
- Keep independent backups of important files.
- Test restoration before relying on the vault.

## 9. Expected Result

The application creates encrypted copies
of files in a separate output directory.

It can restore files into another directory
when the correct passphrase is provided.

## 10. Conclusion

Cryptographic Encryption Vault demonstrates
secure multi-file encryption and decryption
using Python cryptographic techniques.
