import datetime
import sys
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio
import speech_recognition as sr
import pyttsx3

def speak(text):
    print("Jarvis:", text)
    engine = pyttsx3.init()
    engine.setProperty('rate', 160)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        audio = r.listen(source, phrase_time_limit=5)
    try:
        command = r.recognize_google(audio).lower()
        print("You said:", command)
        return command
    except sr.UnknownValueError:
        speak("Sorry, I could not understand that.")
        return ""
    except sr.RequestError:
        speak("Could not reach the internet, sir.")
        return ""

    speak("Jarvis is online. Say something, sir!")

while True:
    command = listen() 
    if "hello" in command:
        speak("Hello sir! Good to see you.")
    elif "how are you" in command:
        speak("I am running smoothly, sir!")
    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")
    elif "date" in command or "day" in command:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {today}")
    elif "stop" in command or "exit" in command:
        speak("Goodbye, sir!")
        break