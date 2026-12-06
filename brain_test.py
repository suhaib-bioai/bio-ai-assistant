import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

command = input("you: ").lower()

if "hello" in command:
    speak("Hello sir! Good to see you.")
elif "how are you" in command:
    speak("i am running smoothly, sir!")
elif "goodbye" in command:
    speak("Goodbye sir, see you soon!")
else:
    speak("Sorry, i did not understand that command.")
          