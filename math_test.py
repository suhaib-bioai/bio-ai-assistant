import pyttsx3
def speak(text):
    print("Jarvis:", text)
    engine = pyttsx3.init()
    engine.setProperty('rate', 160)
    engine.say(text)
    enginee.runAndWait()

command = input("Math (e.g. 12 plus 8): ").lower()
parts = command.split()

num1 = init(parts[0])
op = parts[1]
num2 = init(parts[2])

if op == "Plus" or op == "+":
    speak(f"The answer is {num1 + num2}")
elif op == "minus" or op == "-":
    speak(f"The answeer is {num1- num2}")
elif op == "times" or op == "*":
    speak(f"The answer is {num1 * num2}")
else:
    speak("Try typing: 12 plus 8, 20 minus, or 6 times 4.")