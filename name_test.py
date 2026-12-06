import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)

user_name = input("What is your name?")
greeting = f"Hello {user_name}, welcome back! Ready to built Jarvis?"
print("Jarvis:", greeting)
engine.say(greeting)
engine.runAndWait()