# import speech_recognition as sr
# import webbrowser
# import pyttsx3

# recognizer = sr.Recognizer()
# engine = pyttsx3.init()

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()
# def processCommand(c):    
#     pass

# if __name__ == "__main__":
#     speak("Initializing Jarvis....")
#     while True: 
    
#         r = sr.Recognizer()
       
#     print("recognising....")    
#     try:
#         # print("Sphinx thinks you said " + r.recognize_sphinx(audio))
#         with sr.Microphone() as source:
#             print("Listening...")
#             audio = r.listen(source,timeout=2,phrase_time_limit=1)
         
#         word = r.recognise_google(audio)
#         if(word.lower()=="jarvis"):
#             speak("Ya")  
#     # except sr.UnknownValueError:
#     #     print("Sphinx could not understand audio")
#             with sr.Microphone() as source:
#                 print("Jarvis Active...")
#                 audio = r.listen(source)
#                 command = r.recognize_google(audio)
            
#                 processCommand()
            
#     except Exception as e:
#         print("Error; {0}".format(e))               
   
# import speech_recognition as sr
# import pyttsx3

# recognizer = sr.Recognizer()
# engine = pyttsx3.init()

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()

# def processCommand(command):
#     print("Command received:", command)

# if __name__ == "__main__":
#     speak("Initializing Jarvis")

#     while True:
#         try:
#             with sr.Microphone() as source:
#                 print("Listening for wake word...")
#                 recognizer.adjust_for_ambient_noise(source)
#                 audio = recognizer.listen(source, timeout=5, phrase_time_limit=2)

#             word = recognizer.recognize_google(audio)

#             if word.lower() == "jarvis":
#                 speak("Yes")

#                 with sr.Microphone() as source:
#                     print("Jarvis active, listening for command...")
#                     audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

#                 command = recognizer.recognize_google(audio)
#                 processCommand(command)

#         except sr.WaitTimeoutError:
#             pass
#         except sr.UnknownValueError:
#             pass
#         except KeyboardInterrupt:
#             print("Program stopped")
#             break
#         except Exception as e:
#             print("Error:", e)
import speech_recognition as sr
import pyttsx3
import musiclibrary
import webbrowser

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    print("Command:", c)
    
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open twiter" in c.lower():
        webbrowser.open("https://twiter.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif c.lower().startswith("play"):
      song = c.lower().split(" ")[1]   
      link = musiclibrary.music[song]
      webbrowser.open(link)    
        

if __name__ == "__main__":
    speak("Initializing Jarvis")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=2)

            word = recognizer.recognize_google(audio)

            if word.lower() == "jarvis":
                speak("Yes")

                with sr.Microphone() as source:
                    print("Jarvis active...")
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

                command = recognizer.recognize_google(audio)
                processCommand(command)

        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            pass
        except KeyboardInterrupt:
            print("Stopped")
            break
        except Exception as e:
            print("Error:", e)
 