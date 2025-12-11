# client.py
import json

def store_secret(app_name, encrypted_secret):
    message = {"app": app_name, "secret": encrypted_secret}
    return message

def retrieve_secret(app_name, storage):
    # storage is whatever you saved earlier
    return storage["secret"]

if __name__ == "__main__":
    store_secret("demoapp", "encrypted-string")
    print(retrieve_secret("demoapp"))
