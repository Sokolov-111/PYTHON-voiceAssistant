import os
import time 
import pyttsx3 as ttx
import datetime
import speech_recognition as sr
from   fuzzywuzzy import fuzz

opts = {
    # Bot name
    "alias": ('бот', 'помошник', 'боб', 'моя собственность'),
    # Words, needs delete from voice command
    "tbr":   ('скажи', 'расскажи', 'покажи', 'воспроизведи'),
    # Commands
    "cmds":  {
        "ctime": ('текущее время', 'сейчас времени', 'который час'),
        "radio": ('радио', 'включи музыку'),
        "joke":  ('расскажи шутку', 'пошути', 'расскажи анкдот', 'рассмеши меня')
    }
}

# Voice sintez func
def speak(msg):
    print(f"Bot: {msg}")
    
    # Create new engine for voice init 
    engine = ttx.init()
    
    # Get available voice
    voices = engine.getProperty('voices')
    if len(voices) > 0:
        engine.setProperty('voice', voices[0].id)
    
    engine.say(msg)
    engine.runAndWait()
    engine.stop()

def callback(recognizer, audio):
    try: 
        voice = recognizer.recognize_google(audio, language = "ru-RU")
        print("[log] Recognizing: " + voice)

        if voice.startswith(opts["alias"]):
            cmd = voice

            for x in opts['alias']:
                cmd = cmd.replace(x, "").strip()

            for x in opts['tbr']:
                cmd = cmd.replace(x, "").strip()

            cmd = recognizeCmd(cmd)
            executeCmd(cmd['cmd'])
        
    except sr.UnknownValueError:
        print("[log] Voice not recognized")
    except sr.RequestError:
        print("[log] Error connect with recognize server")
    except Exception as e:
        print(f"[log] Error : {e}")

def recognizeCmd(cmd):
    RC = {'cmd': '', 'percent': 0}
    for c, v in opts['cmds'].items():
        for x in v:
            vrt = fuzz.ratio(cmd, x)
            if vrt > RC['percent']:
                RC['cmd'] = c
                RC['percent'] = vrt

    return RC

def executeCmd(cmd):
    if cmd == 'ctime':
        now = datetime.datetime.now()
        speak("Now "+ str(now.hour) + ":" + str(now.minute))

    elif cmd == "radio":
        os.system("C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\AIMP\\AIMP.exe")

    elif cmd == 'joke':
        jokes = [
            "Однажды я увидел как на рельсах поезд задавил чернокожего мужчину. В тот день я пожалел что не стал водителем поезда.",
            "Почему программисты так плохо паркуются? Потому что они всегда ищут место с номером 0.",
            "Что сказал один массив другому? Не указывай на меня!",
            "Как называется IT-специалист с весом 200 кг? Мегабайт."
        ]
        import random
        joke = random.choice(jokes)
        speak(joke)

    else:
        speak("Command not recognized, pleace repeat.")

r = sr.Recognizer()
m = sr.Microphone(device_index = 1)

with m as source:
    r.adjust_for_ambient_noise(source)

speak_engine = ttx.init()

voices = speak_engine.getProperty('voices')
speak_engine.setProperty('voice', voices[0].id)

speak("Приветствую вас, мой повелитель ! Ваш верный слуга вас слушает")

stop_listening = r.listen_in_background(m, callback)
while True: time.sleep(0.1)