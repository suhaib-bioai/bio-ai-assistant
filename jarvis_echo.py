import sys
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio
import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

r = sr.Recognizer()
with sr.Microphone() as source:
    r.adjust_for_ambient_noise(source, duration=1)
    speak("I am listening, sir.")
    audio = r.listen(source)

try:
    command = r.recognize_google(audio)
    print("You said:", command)
    speak("You said " + command)
except sr.UnknownValueError:
    speak("Sorry, I could not understand that.")
except sr.RequestError:
    speak("Could not reach the internet, sir.")