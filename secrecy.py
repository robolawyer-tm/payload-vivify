# secrecy.py
from cryptography.fernet import Fernet

def encrypt_secret(secret_text, key):
    cipher = Fernet(key)
    return cipher.encrypt(secret_text.encode()).decode()

def decrypt_secret(token, key):
    cipher = Fernet(key)
    return cipher.decrypt(token.encode()).decode()

if __name__ == "__main__":
    key = Fernet.generate_key()
    encrypted = encrypt_secret("mypassword123", key)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypt_secret(encrypted, key))
