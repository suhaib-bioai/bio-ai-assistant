import sys
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio
import speech_recognition as sr
r = sr.Recognizer()
with sr.Microphone() as source:
    print("Listening... say something!")
    audio = r.listen(source)
    print("You said:", r.recognize_google(audio))