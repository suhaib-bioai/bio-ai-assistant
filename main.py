import sys
from voice_io import VoiceEngine
from brain_router import route_command


def main():
    silent = "--text" in sys.argv
    io = VoiceEngine(text_mode=silent)
    io.speak("Bio-AI Assistant online. How can I help you, sir?")

    while True:
        command = io.listen()
        if not command:
            continue
        reply = route_command(command)
        if reply == "EXIT":
            io.speak("Powering down. Goodbye, sir!")
            break
        io.speak(reply)


if __name__ == "__main__":
    main()