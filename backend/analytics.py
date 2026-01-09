import json
import os

FILE = "../data/analytics.json"

def record_usage(cmd):
    os.makedirs("data", exist_ok=True)
    if os.path.exists(FILE):
        with open(FILE) as f:
            data = json.load(f)
    else:
        data = {}

    data[cmd] = data.get(cmd, 0) + 1

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_stats():
    if not os.path.exists(FILE):
        return {}
    with open(FILE) as f:
        return json.load(f)
