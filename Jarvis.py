from cgitb import reset
from time import sleep
from typing_extensions import Self
import pyttsx3 #pip install pyttsx3
import speech_recognition as sr #pip install speechRecognitionFR
import datetime 
import wikipedia #pip install wikipedia
import webbrowser as wb
import os
import smtplib
import sys#pip install sys
import cv2
import pyjokes
import pyautogui#pip install pyautogui
from Translator import translategl
import self #pip install self
import typing_extensions #pip install typing-extensions
from selenium import webdriver #pip install selenium
import requests
from bs4 import BeautifulSoup #pip install bs4
import keyboard #pip install keyboard
import NewsRead
 
engine = pyttsx3.init()
voices = engine.getProperty('voices')
#print(voices[1].id)
engine.setProperty('voice', voices[0].id)
rate = engine.setProperty("rate",170)
chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"


def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good Afternoon!")   

    else:
        speak("Good Evening!")
    speak("I am Jarvis Sir. Please tell me how may I help you")
  

def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        print(e)    
        print("Say that again please...")  
        return "None"
    return query     

#Email
def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('youremail@gmail.com', 'your-password')
    server.sendmail('youremail@gmail.com', to, content)
    server.close()

#Jokes
def jokes():
    my_jokes = pyjokes.get_joke('en', category='neutral')
    print(my_jokes)
    speak(my_jokes)

#web search commands 
def open_chrome():
    url = "https://www.google.co.in/"
    wb.get(chrome_path).open(url)

#Alarm
def alarm(query):
    timehere = open("Alarmtext.txt","a")
    timehere.write(query)
    timehere.close()
    os.startfile("Alarm.py")

#Weather And Temperature
def temperature():
            city = query.split("in", 1)
            soup = BeautifulSoup(requests.get(f"https://google.com/search?q=weather+in+{city[1]}").text, "html.parser")
            region = soup.find("span", class_="BNeawe tAd8D AP7Wnd")
            temp = soup.find("div", class_="BNeawe iBp4i AP7Wnd")
            day = soup.find("div", class_="BNeawe tAd8D AP7Wnd")
            weather = day.text.split("m", 1)
            temperature = temp.text.split("C", 1)
            speak("Its Currently"+weather[1]+" and "+temperature[0]+"Celcius"+" in "+region.text)
            print("Its Currently"+weather[1]+" and "+temperature[0]+"Celcius"+" in "+region.text)   
 
#wikipedia search
if __name__ == "__main__":
    wishMe()
    while True:
    # if 1:
        query = takeCommand().lower()

        # Logic for executing tasks based on query
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

#about hi job
        elif 'how are you' in query:
            speak("I am fine, and you")
            print("I am fine, and you")

        elif "who are you" in query:
            speak("I am the personal assistant of darsh yadav")

        elif "what is your name" in query:
            speak("my name is jarvis")

#open on chrome
        elif "open chrome" in query:
            open_chrome()
          
        elif "search" in query:
            speak("what should I search")
            search = takeCommand().lower()
            wb.get(chrome_path).open_new_tab(search + ".com")
            
        elif 'start anime' in query:
            wb.get(chrome_path).open_new_tab("animixplay.to")

#open camera
        elif "open camera" in query:
            cap = cv2.VideoCapture(0)
            while True:
                ret, img = cap.read()
                cv2.imshow('webcam', img)
                k = cv2.waitKey(50)
                if k==27:
                    break;
            cap.release()
            cv2.destroyAllWindows()  
            
#song 
        if 'play music' in query:
            speak("sir what song should I play")
            song = takeCommand().lower()
            wb.open(f'https://open.spotify.com/search/{song}')
            sleep(5)
            pyautogui.click(x=784, y=536)
            speak('Playing' + song) 

        elif 'add this song to the playlist' in query:
            speak("which song should i add?")
            song1 = takeCommand().lower()
            wb.open(f'https://open.spotify.com/search/{song1}')
            sleep(13)
            pyautogui.click(x=1844, y=343)
            sleep(3)
            pyautogui.click(x=1757, y=700)
            sleep(3)
            pyautogui.click(x=1431, y=333)

        elif 'like this song' in query:
            speak("which song should i like")
            song2 = takeCommand().lower()
            wb.open(f'https://open.spotify.com/search/{song2}')
            sleep(10)
            pyautogui.click(x=1736, y=343)
            sleep(5)
            speak("this is my favourite song too") 

#translate command
        elif "translate" in query:
                    from Translator import translategl
                    query = query.replace("jarvis","")
                    query = query.replace("translate","")
                    translategl(query)

#temperature
        elif "weather" in query:
            temperature()
                   
#time 
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")    
            speak(f"Sir, the time is {strTime}")


#Smart Home Automation
        elif "activate the smart bulb" in query:
            speak('opening the smart bulb')
            keyboard.press_and_release('windows + s')
            sleep(3)
            keyboard.write('app: blue 5')
            sleep(3)
            keyboard.press('enter')
            sleep(5)
            pyautogui.click(x=1599, y=129)
            sleep(45)
            pyautogui.click(x=1687, y=213)
            sleep(30)
            pyautogui.click(x=405, y=326)
            speak('started the bulb')

        elif "close the bulb" in query:
            sleep(5)
            pyautogui.click(x=416, y=293)
            speak("closed the bulb")
          
        elif "change the colour" in query:
            speak("changing the colour")
            sleep(5)
            pyautogui.click(x=300, y=368)
            sleep(5)
            pyautogui.click(x=915, y=480)
            sleep(5)
            pyautogui.scroll(-500)
            sleep(5)
            pyautogui.click(x=1079, y=834)
            speak("changed the colour")

        # elif "change brightness" in query:
        #     sleep(5)
        #     pyautogui.

#Youtube computer
        elif "pause" in query:
            pyautogui.press("k")
            speak("Video paused")

        elif "play" in query:
            pyautogui.press("k")
            speak("video played")

        elif "Mute" in query:
            pyautogui.press("m")
            speak("Video muted")

        elif "volume up" in query:
            from keyboard import volumeup
            speak("Turning volume up,Sir")
            volumeup()

        elif "volume down" in query:
            from keyboard import volumedown
            speak("Turning volume down,Sir")
            volumedown()

#News Headline
        elif "news" in query:
            from NewsRead import latestnews
            latestnews()

#alarm
        elif "set an alarm" in query:
            print("input time example:- 10 and 10 and 10")
            speak("Set the time")
            a = input("Please tell the time :- ")
            alarm(a)
            speak("Done,sir")

# apps
        elif "open command prompt" in query:
            os.system("start cmd") 

        elif 'open code' in query:
            codePath = "C:\\Users\\ACER\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'open epic game' in query:
            gamePath = "C:\\Program Files (x86)\\Epic Games\\Launcher\\Portal\\Binaries\\Win32\\EpicGamesLauncher.exe"
            os.startfile(gamePath)
        
        elif 'open editor' in query:
            editorPath = "C:\\Program Files\\Adobe\\Adobe Premiere Pro 2022\\Adobe Premiere Pro.exe"
            os.startfile(editorPath)

        elif 'open photoshop' in query:
            photoshoppath = "C:\\Program Files (x86)\\Adobe Photoshop CS6\\Photoshop.exe"
            os.startfile(photoshoppath)
        
        elif 'open animate' in query:
            animatepath = "C:\\Program Files\\Adobe\\Adobe Animate 2022\\Animate.exe"
            os.startfile(animatepath)

        elif 'open audacity' in query:
            audacitypath = "D:\\Audacity\\Audacity.exe" 
            os.startfile(audacitypath)

        elif 'open minecraft' in query:
            minecraftpath = "C:\\minecraft\\Minecraft Launcher\\MinecraftLauncher.exe"
            os.startfile(minecraftpath)

        elif 'open fall guys' in query:
            fallguyspath = "steam://rungameid//1097150"
            os.startfile(fallguyspath)

        elif 'open steam' in query:
            steamPath = "C:\\Program Files (x86)\\Steam\\steam.exe"
            os.startfile(steamPath)

        elif 'email to darsh' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "darshyadav1976@gmail.com"    
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry my friend dishu bhai. I am not able to send this email")    

        elif"joke" in query:
            jokes() 

        elif "sleep" in query:
            speak("thank you for your time, have a nice day")
            sys.exit()


        speak ("any thing else sir")