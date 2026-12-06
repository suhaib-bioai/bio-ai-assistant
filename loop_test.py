import random
import pyttsx3

def speak(text):
    print("JARVIS:", text)
    engine = pyttsx3.init()
    engine.setProperty('rate', 160)
    engine.say(text)
    engine.runAndWait()

greetings = ["Hello sir!", "Welcome back, sir!", "Jarvis online and ready."]
speak(random.choice(greetings))

while True:
    command = input("You: ").lower()

    if "hello" in command:
        speak(random.choice(greetings))
    elif "how are you" in command:
        speak("I am running smoothly, sir!")
    elif "stop" in command or "exit" in command:
        speak("Powering down. Goodbye, sir!")
        break
    else:
        speak("Sorry, I did not understand that.")