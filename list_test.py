import random
import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)

greetings = [
    "Hello sir, ready when you are.",
    "Welcome back, sir!",
    "Good to see you, sir. What is the plan today?",
    "Jarvis online and ready to help.",
    "Hey sir, let us build something great!"
]

reply = random.choice(greetings)
print("Jarvis:", reply)
engine.say(reply)
engine.runAndWait()