from gtts import gTTS
import os

name = input("Enter your name:")

mytext = "hello {}, welcome to Learn Apply Build!".format(name)

language = 'en'

myobj = gTTS(text=mytext, lang=language, slow=False)

myobj.save("welcome.mp3")

os.system("start welcome.mp3")