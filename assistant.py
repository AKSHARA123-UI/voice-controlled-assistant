import speech_recognition as sr
import pyttsx3
import datetime
import os
import webbrowser
import urllib.parse
import random

print("Voice Controlled Assistant Started")

r = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init()
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)  # Optional: reduces background noise issues
        audio = r.listen(source)
    try:
        print("Recognizing...")
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

# Greeting
speak("Hello Chotu, I am your voice controlled assistant")

# Jokes list
jokes = [
    "Why did the computer get cold? Because it forgot to close its windows.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why was the math book sad? Because it had too many problems."
]

# Music folder path (update to your folder containing songs)
music_folder = r"C:\Users\Aksha\Music"

# Listening loop
while True:
    command = listen()
    print("DEBUG COMMAND:", command)

    if "exit" in command or "stop" in command or "bye" in command:
        speak("Goodbye Chotu")
        break

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "youtube" in command:
        if "play" in command:
            # Extract song name after 'play'
            song = command.split("play", 1)[1].strip()
            if song:
                query = urllib.parse.quote(song)
                url = f"https://www.youtube.com/results?search_query={query}"
                webbrowser.open(url)
                speak(f"Searching YouTube for {song}")
            else:
                webbrowser.open("https://www.youtube.com")
                speak("Opening YouTube")
        else:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {current_time}")

    elif "joke" in command:
        speak(random.choice(jokes))

    elif "music" in command or "play music" in command:
        try:
            songs = os.listdir(music_folder)
            if songs:
                song_to_play = os.path.join(music_folder, random.choice(songs))
                os.startfile(song_to_play)
                speak(f"Playing {os.path.basename(song_to_play)}")
            else:
                speak("No music files found in the folder")
        except Exception as e:
            speak("Sorry Chotu, I cannot play music right now")
            print("Error:", e)

    else:
        speak("Sorry, I did not understand")





