import sys
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio
import speech_recognition as sr

r = sr.Recognizer()
with sr.Microphone() as source:
   print("Adjusting for room noise... stay quiet for 1 second.")
   r.adjust_for_ambient_noise(source, duration=1) 
   print("Listening... say samething!")
   audio = r.listen(source)

try:
   text = r.recognize_google(audio)
   print("You said:", text)
except sr.UnknownValueError:
    print("Sorry, I could not understand that.")
except sr.RequestError:
    print("Could not reach the internet. Please check Wi-Fi.")
   
