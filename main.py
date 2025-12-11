# main.py
from vivify import build_payload
from freeze import freeze_payload
from secrecy import encrypt_secret, decrypt_secret
from client import store_secret, retrieve_secret
from server import handle_store, handle_retrieve
from baseline import compare_baseline
from cryptography.fernet import Fernet

def run_pipeline():
    payload = build_payload("demoapp", {"username": "alice", "password": "mypassword123"})
    frozen = freeze_payload(payload)

    key = Fernet.generate_key()
    encrypted = encrypt_secret(frozen, key)

    message = store_secret("demoapp", encrypted)
    handle_store(message)

    retrieved = handle_retrieve("demoapp")["secret"]
    thawed = decrypt_secret(retrieved, key)
    print("Decrypted payload:", thawed)

    compare_baseline(thawed, "baseline.json")

if __name__ == "__main__":
    run_pipeline()
