import json
import os

LOG_FILE = "study_log.json"


def load_log():
    if not os.path.exists(LOG_FILE):
        return {}
    with open(LOG_FILE, "r") as f:
        return json.load(f)


def save_log(data):
    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=2)


if __name__ == "__main__":
    log = load_log()
    log["2026-12-07"] = {"biology": 2.0, "physics": 1.5}
    save_log(log)
    print("Saved study log:", load_log())