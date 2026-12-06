import pyttsx3
def speak(text):
    print("Jarvis:", text)
    engine = pyttsx3.init()
    engine.setProperty('rate', 160)
    engine.say(text)
    engine.runAndWait()

replies = {
    "who are you": "I am Jarvis, your pesonal AI assistant.",
    "who made you": "You built me from scratch in python, sir!",
    "thank you": "You are always welcome, sir.",
    "motivate me": "Small steps every day built big results. Keep going!",
    "good morning": "Good morning, sir! Ready to win the day?"
}

command = input("You: ").lower()

if command in replies:
    speak(replies[command])
else:
    speak("I do not have a saved reply for that yet.")