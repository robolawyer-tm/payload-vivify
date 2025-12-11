# baseline.py
def compare_baseline(payload, baseline_file):
    print(f"Comparing payload to {baseline_file}")
    # stub: always diverges
    return {"divergence": 3}

if __name__ == "__main__":
    print(compare_baseline({"app":"demoapp"}, "baseline.json"))
