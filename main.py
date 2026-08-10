import speech_recognition as sr
import webbrowser
import musicLibrary
import requests
import asyncio
import edge_tts
from playsound import playsound
import os
from client import ask_nexa

# pip install pocketsphinx

recognizer = sr.Recognizer()

newsapi = "352cc4bc6a4b4d0a875a3f967ae4b279"

def speak(text):
    print("Speaking:", text)

    async def generate():
        communicate = edge_tts.Communicate(
            text=text,
            voice="en-US-JennyNeural"
        )
        await communicate.save("voice.mp3")

    asyncio.run(generate())

    playsound("voice.mp3")

    if os.path.exists("voice.mp3"):
        os.remove("voice.mp3")

def startup_sound():
    if not os.path.exists("initializing.mp3"):
        print("Creating startup voice...")
        
        async def generate():
            communicate = edge_tts.Communicate(
                text="Initializing Nexa...",
                voice="en-US-JennyNeural"
            )
            await communicate.save("initializing.mp3")

        asyncio.run(generate())

    playsound("initializing.mp3")

def processCommand(c):

    # Open web browser

    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")

    # Play music

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link =musicLibrary.music[song]
        webbrowser.open(link)

    # NEWS headlines

    elif "news" in c.lower():
        print("Getting the news...")

        r = requests.get(
            f"https://newsapi.org/v2/everything?q=India&language=en&sortBy=publishedAt&pageSize=5&apiKey={newsapi}"
        )

        print("Status code:", r.status_code)

        if r.status_code == 200:
            data = r.json()
            articles = data.get("articles", [])

            print("Number of articles:", len(articles))

            if len(articles) == 0:
                speak("Sorry, I couldn't find any news.")
            else:
                speak("Here are the latest news headlines.")

                for article in articles:
                    title = article.get("title")

                    if title:
                        # print("News:", title)
                        speak(title)

        else:
            print("News API error:")
            print(r.text)
            speak("Sorry, I couldn't get the news.")

    else:
        answer = ask_nexa(c)
        print("Nexa AI:", answer)
        speak(answer)



if __name__ == "__main__":
    # speak("Initializing nexa...")
    startup_sound()
    
    while True:
        r = sr.Recognizer()

        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)

            word = r.recognize_google(audio)
            
            if "nexa" in word.lower():
                speak("Yes")     
                

                # Listen for command
                with sr.Microphone() as source:
                    print("nexa active...")
                    audio = r.listen(source)

                    command = r.recognize_google(audio)
                    print("Command: ", command)
                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))
