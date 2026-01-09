import json
import os

HISTORY_FILE = "../data/history.json"

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r") as f:
            data = f.read().strip()
            if data == "":
                return []
            return json.loads(data)
    except:
        return []

def save_history(command):
    history = load_history()
    history.append(command)

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)
