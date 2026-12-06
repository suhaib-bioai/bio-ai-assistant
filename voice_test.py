import pyttsx3
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 110)
engine.setProperty('volume', 1.0)
engine.say("Mea, bachau")
engine.runAndWait()