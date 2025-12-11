# server.py

def store_secret(app_name, encrypted_secret):
    message = {"app": app_name, "secret": encrypted_secret}
    return message

def retrieve_secret(app_name, storage):
    # storage is whatever you saved earlier
    return storage["secret"]

storage = {}

def handle_store(message):
    storage[message["app"]] = message
    return True

def handle_retrieve(app_name):
    return storage.get(app_name, {})

if __name__ == "__main__":
    handle_store({"app": "demoapp", "secret": "encrypted-string"})
    print(handle_retrieve("demoapp"))
