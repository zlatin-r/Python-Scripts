import pyttsx3

engine = pyttsx3.init()

# List available voices
voices = engine.getProperty('voices')

for i, voice in enumerate(voices):
    print(f"{i}: {voice.name} ({voice.id})")

# Set voice, rate, and volume
engine.setProperty('voice', voices[22].id)
engine.setProperty('rate', 140)
engine.setProperty('volume', 0.9)

text = "Hello! This is a customized voice speaking through Python."

engine.say(text)
engine.runAndWait()
