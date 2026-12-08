import datetime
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


def log_hours(subject, hours):
    log = load_log()
    today = datetime.date.today().isoformat()
    subject = subject.lower()

    if today not in log:
        log[today] = {}

    old_hours = log[today].get(subject, 0.0)
    log[today][subject] = round(old_hours + float(hours), 2)
    save_log(log)
    return f"logged {hours} hours for {subject}. Toaday's total: {log[today][subject]} hours."


if __name__ == "__main__":
    print(log_hours("biology", 1.5))
    print(log_hours("physics", 1.0))
    print(log_hours("biology", 0.5))
    print("Full log:", load_log())