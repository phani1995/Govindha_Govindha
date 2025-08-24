import pyttsx3

# Initialize the TTS engine
engine = pyttsx3.init()

# ... (setting properties and speaking)

text = "From your account Rupees 100  Govindha Govindha"

# Speak the text and wait for it to finish
engine.say(text)
engine.runAndWait()

# Save the audio to a file
engine.save_to_file(text, './data/hello.mp3')
engine.runAndWait()