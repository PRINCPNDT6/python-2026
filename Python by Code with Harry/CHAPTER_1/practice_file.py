import pyttsx3
engine = pyttsx3.init()

# engine.say("I will speak this text, and i will improve my english")
# engine.runAndWait()


import os

directory_path = '/'

contents = os.listdir(directory_path)

for item in contents:
    print(item)