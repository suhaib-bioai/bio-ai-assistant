import sys
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio
import speech_recognition as sr
import pyttsx3


class VoiceEngine:
    def __init__(self, text_mode=False, rate=160):
        self.text_mode = text_mode
        self.rate = rate

    def speak(self, text):
        print("Bio-AI:", text)
        if not self.text_mode:
            engine = pyttsx3.init()
            engine.setProperty('rate', self.rate)
            engine.say(text)
            engine.runAndWait()

    def listen(self):
        if self.text_mode:
            return input("You: ").strip().lower()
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
            self.speak("Sorry, I could not understand that.")
            return ""
        except sr.RequestError:
            self.speak("Could not reach the internet.")
            return ""


if __name__ == "__main__":
    silent = "--text" in sys.argv
    io = VoiceEngine(text_mode=silent)
    io.speak("VoiceEngine is online. Say or type something!")
    msg = io.listen()
    if msg:
        io.speak(f"Received: {msg}")