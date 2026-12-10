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

def get_summary():
    log = load_log()
    if not log:
        return "No  study hours logged yet."

    today = datetime.date.today()
    weekly_total = 0.0
    for i in range(7):
        day = (today - datetime.timedelta(days=i)).isoformat()
        if day in log:
            weekly_total += sum(log[day].values())

    streak = 0
    day_check = today
    while day_check.isoformat() in log:
        streak += 1
        day_check -= datetime.timedelta(days=1)

    return f"Your 7-days total is {round(weekly_total, 2)} hours, and your study streak is {streak} days."

if __name__ == "__main__":
    print(log_hours("biology", 1.5))
    print(get_summary())