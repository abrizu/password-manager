from cryptography.fernet import Fernet
import os

key = os.getenv("FERNET_KEY")

if not key:
    raise ValueError("Key not found.")

ENCRYPTION_KEY = key
cipher = Fernet(ENCRYPTION_KEY)

def encrypt_password(password: str) -> str:
    return cipher.encrypt(password.encode()).decode()

def decrypt_password(encrypted_password: str) -> str:
    return cipher.decrypt(encrypted_password.encode()).decode()
