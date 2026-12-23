from skills.scorecard import log_hours, get_summary
from skills.bio_quiz import DeckManager
from skills.dna_tools import gc_content, reverse_complement, translate_dna

deck = DeckManager()
active_card = None
import datetime
import webbrowser

NAMAZ_TIMES = {
    "Fajr": "06:25 AM",
    "Dhuhr": "01:15 PM",
    "Asr": "03:15 PM",
    "Maghrib" : "05:10 PM",
    "Isha" : "06:50 PM",
}

STUDY_PLAN = (
    "Sat-Thu: 8:10 to 9:10 PM AI cooding (1 hr)."
    "FRIDAY: 2hr AI built. Daily focus: NSEB PHYSICS & MATH."
)


def route_command(command):
    global active_card
    if active_card is not None and command not in ("exit", "quit"):
        result = deck.check_answer(active_card, command)
        active_card = None
        return result
    if "stop" in command or "exit" in command:
        return "EXIT"
    elif "hello" in command or "hi" in command:
        return "Hello sir! Bio-AI Assistant is ready."
    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The time is {now}."
    elif "date" in command or "day" in command:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today}."
    elif "namaz" in command or "prayer" in command:
        schedule = ", ".join(f"{k} at {v}" for k, v in NAMAZ_TIMES.items())
        return f"Today's Namaz schedule: {schedule}."
    elif "study streak" in command or "study summary" in command:
        return get_summary()
    elif command.startswith("log "):
        try:
            parts = command.split()
            hours = float(parts[1])
            subject = parts[-1]
            return log_hours(subject, hours)
        except (ValueError, IndexError):
            return "Please say something like: log 2 hours biology"
    elif "study" in command or "schedule" in command:
        return STUDY_PLAN
    elif "youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening  Youtube, sir."
    elif "google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google, sir."
    elif "quiz" in command:
        active_card = deck.get_next_cards()
        return active_card["question"]

    elif "export" in command:
        return deck.export_csv()
    
    elif command.startswith("gc "):
        seq = command.split()[-1]
        return f"GC content is {gc_content(seq)} percent."

    elif command.startswith("complement "):
        seq = command.split()[-1]
        return f"Reverse complement is {reverse_complement(seq)}."

    elif command.startswith("translate "):
        seq = command.split()[-1]
        return f"Protein sequence is {translate_dna(seq)}."

    else:
        return "Sorry, I do recognize that command yet."


if __name__ == "__main__": 
    for test in ["hello", "time", "namaz", "study"]:
        print(f"Test '{test}'-> {route_command(test)}")                 