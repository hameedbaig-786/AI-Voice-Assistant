import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

# text to speech engine
engine = pyttsx3.init()

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except:
        print("Say that again please...")
        return "None"
    return query.lower()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening! I am Assistant Robot, how can I help you?")


if __name__ == "__main__":
    wishMe() 
    while True:
        query = takeCommand()

        if 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")
            

        elif 'open google' in query:
            webbrowser.open("https://google.com")
            speak("Opening Google")
            
        elif 'open notepad' in query or 'open notepad' in query:
            os.system("notepad")

        elif 'exit' in query or 'quit' in query:
            speak("Goodbye hameed")
            break
        else:
            print("...invalid speech...")
