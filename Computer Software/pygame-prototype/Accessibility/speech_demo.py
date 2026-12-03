import speech_recognition as sr

# Create a Recognizer instance
recogniser = sr.Recognizer()

# Use the default microphone as the audio source
with sr.Microphone() as source:
    print("Listening...")

    # Adjust for ambient noise
    recogniser.adjust_for_ambient_noise(source)

    # Listen for audio input
    audio = recogniser.listen(source)

    print("Recognising...")

    try:
        # Recognize speech using PocketSphinx
        text = recogniser.recognize_sphinx(audio)
        print("You said:", text)
    except sr.UnknownValueError:
        print("Sorry, could not understand audio.")
    except sr.RequestError as e:
        print("Error:", e)
