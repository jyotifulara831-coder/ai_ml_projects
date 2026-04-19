import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser

# Initialize text-to-speech
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't understand")
        return ""

def wish():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

def run_assistant():
    wish()
    speak("I am your voice assistant. How can I help you?")

    while True:
        command = listen()

        if "time" in command:
            time = datetime.datetime.now().strftime("%H:%M")
            speak("The time is " + time)

        elif "wikipedia" in command:
            speak("Searching Wikipedia...")
            topic = command.replace("wikipedia", "")
            try:
                result = wikipedia.summary(topic, sentences=2)
                speak(result)
            except:
                speak("Sorry, I couldn't find information.")

        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            speak("Opening Google")

        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")

        elif "exit" in command or "bye" in command:
            speak("Goodbye!")
            break

        elif command != "":
            speak("I can do limited tasks right now.")

# Run
run_assistant()