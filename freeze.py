# freeze.py
import json

def freeze_payload(payload):
    return json.dumps(payload)

if __name__ == "__main__":
    sample = {"app": "demoapp", "payload": {"username": "alice"}}
    print(freeze_payload(sample))
