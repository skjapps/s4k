import sys
import threading

import speech_recognition as sr


class RealTimeSpeechRecognizer:
    def __init__(self):
        self.recognition_thread = None
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.running = False
        self.current_word = None

    def start_recognition(self):
        self.running = True
        print("Listening...")

        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)

            # Start a continuous loop for speech recognition
            while self.running:
                audio = self.recognizer.listen(source)

                try:
                    # Recognize speech using PocketSphinx
                    text = self.recognizer.recognize_sphinx(audio)
                    self.current_word = text
                    print("You said:", text)
                except sr.UnknownValueError:
                    print("Sorry, could not understand audio.")
                except sr.RequestError as e:
                    print("Error:", e)

    def stop_recognition(self):
        self.running = False

    def exit(self):
        self.stop_recognition()
        if self.recognition_thread and self.recognition_thread.is_alive():
            # Wait for the recognition thread to finish
            self.recognition_thread.join()
        sys.exit()

    def get_current_word(self):
        return self.current_word


# Example usage:
if __name__ == "__main__":
    recogniser = RealTimeSpeechRecognizer()
    recogniser.start_recognition()  # Starts continuous speech recognition
    # recogniser.stop_recognition()
    # You can then call recognizer.get_current_word() in your game loop to get the current recognized word
