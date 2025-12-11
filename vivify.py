# vivify.py
def build_payload(app_name, data):
    return {"app": app_name, "payload": data}

if __name__ == "__main__":
    print(build_payload("demoapp", {"username": "alice"}))
