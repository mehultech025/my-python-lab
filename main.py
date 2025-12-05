import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from openai import OpenAI
from dotenv import load_dotenv
import os


# def recognize_speech_from_mic():
#     recognizer = sr.Recognizer()
#     microphone = sr.Microphone()

#     with microphone as source:
#         print("Adjusting for ambient noise...")
#         recognizer.adjust_for_ambient_noise(source)
#         print("Listening...")
#         audio = recognizer.listen(source)

#     try:
#         print("Recognizing speech...")
#         transcription = recognizer.recognize_google(audio)
#         print("You said: " + transcription)
#     except sr.RequestError:
#         print("API unavailable or unresponsive")
#     except sr.UnknownValueError:
#         print("Unable to recognize speech")
load_dotenv()

def speak_text(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()



def aiProcess(command):
    client = OpenAI(api_key= os.getenv("OPENAI_API_KEY"),
    )

    response = client.responses.create(
    model="gpt-5-nano",
    input=command,
    store=True,
    )
    print(f"AI Response: {response.output_text}")
    return response.output_text

    


def processCommand(command):
        print("Processing command:", command)
        if command == "exit":                                   
            speak_text("Goodbye!")
            exit()
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak_text("Opening YouTube")
        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            speak_text("Opening Google")
        elif "open stack overflow" in command:
            webbrowser.open("https://stackoverflow.com")
            speak_text("Opening Stack Overflow")
        elif command.lower().startswith("play"):
            song = command.lower().split(" ")[1]
            link = musiclibrary.music[song]
            webbrowser.open(link)
        elif "news" in command.lower():
            result = requests.get(f"https://gnews.io/api/v4/search?q=example&lang=en&country=us&max=10&apikey=5f50be3c0af27dfbfb45ab3139e18633")
            if result.status_code == 200:
                # Parse the JSON response
                data = result.json()

                # Extract the articles
            articles = data.get('articles', [])
            if not articles:
                speak_text("No news articles found.")
                return
            # Print the headlines
            for article in articles:
                speak_text(article['title'])
        else:
            output = aiProcess(command)
            print("AI Response:", output)
            speak_text(output) 

if __name__ == "__main__":
    # recognize_speech_from_mic()
    speak_text("Hello, I am Jarvis")

    while True:
        r = sr.Recognizer()
        newsapi = "5f50be3c0af27dfbfb45ab3139e18633"
        print("Listening...")
        
        try:
                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source)
                    audio = r.listen(source,timeout=2,phrase_time_limit=1)
                word = r.recognize_google(audio)
                print("You said: {}".format(word))
                if(word.lower() == "jarvis"):
                    speak_text("Yes")
                    with sr.Microphone() as source:
                        r.adjust_for_ambient_noise(source)
                        print("Jarvis Active...")
                        audio = r.listen(source)
                        command = r.recognize_google(audio)
                        print("Command: {}".format(command))

                        processCommand(command.lower())
        except Exception as e:
                            print("Error:", e)   # ✅ print actual error instead of hiding it
                            continue

    # while True:
    #     command = input("Enter your command (or 'exit' to quit): ").lower()
    #     if command == "exit":
    #         break
    #     elif "open youtube" in command:
    #         webbrowser.open("https://www.youtube.com")
    #         speak_text("Opening YouTube")
    #     elif "open google" in command:
    #         webbrowser.open("https://www.google.com")
    #         speak_text("Opening Google")
    #     elif "open stack overflow" in command:
    #         webbrowser.open("https://stackoverflow.com")
    #         speak_text("Opening Stack Overflow")
    #     else:
    #         speak_text("Command not recognized. Please try again.")