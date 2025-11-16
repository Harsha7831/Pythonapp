import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 160)
engine.setProperty('volume', 1.0)

text = "Hello, this is offline text to speech working perfectly."
engine.say(text)
engine.runAndWait()
