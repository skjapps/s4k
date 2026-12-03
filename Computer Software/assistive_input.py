from vosk import Model, KaldiRecognizer
import pyaudio
from queue import Queue
from threading import Thread
import os
import cv2
import dlib
import numpy as np
from keras.models import model_from_json
from keras.preprocessing import image
import tensorflow as tf
import logging

# Files (models and data) required in the specified "data" folder next to this script.

class EmotionEyeTracker:
    def __init__(self):
        self.model = model_from_json(open("data/fer.json", "r").read())
        self.model.load_weights('data/fer.h5')
        self.face_haar_cascade = cv2.CascadeClassifier('data/haarcascade_frontalface_default.xml')
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor("data/shape_predictor_68_face_landmarks.dat")
        self.cap = cv2.VideoCapture(0)
        self.alpha = 0.2
        self.left_eye_smoothed = np.zeros(2, dtype=np.float32)
        self.right_eye_smoothed = np.zeros(2, dtype=np.float32)
        self.current_emotion = None
        self.left_eye_position = None
        self.right_eye_position = None
        self.running = False
        self.tracker_thread = None

        # Set logging level to ERROR to suppress info and warning messages
        os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
        tf.get_logger().setLevel(logging.ERROR)

    def start_tracking(self):
        self.tracker_thread = Thread(target=self.run)
        self.tracker_thread.start()

    def run(self):
        self.running = True
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                continue
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.detector(gray)
            faces_detected = self.face_haar_cascade.detectMultiScale(gray, 1.32, 5)

            for (x, y, w, h) in faces_detected:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), thickness=7)
                roi_gray = gray[y:y + w, x:x + h]
                roi_gray = cv2.resize(roi_gray, (48, 48))
                img_pixels = image.img_to_array(roi_gray)
                img_pixels = np.expand_dims(img_pixels, axis=0)
                img_pixels /= 255

                # Verbose 0 = less output text
                predictions = self.model.predict(img_pixels, verbose=0)
                max_index = np.argmax(predictions[0])
                emotions = ('angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral')
                self.current_emotion = emotions[max_index]

                cv2.putText(frame, self.current_emotion, (int(x), int(y)), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255),
                            2)

            for face in faces:
                landmarks = self.predictor(gray, face)
                left_eye = np.array([(landmarks.part(i).x, landmarks.part(i).y) for i in range(36, 42)],
                                    dtype=np.int32)
                right_eye = np.array([(landmarks.part(i).x, landmarks.part(i).y) for i in range(42, 48)],
                                     dtype=np.int32)
                self.left_eye_position = np.mean(left_eye, axis=0).astype(int)
                self.right_eye_position = np.mean(right_eye, axis=0).astype(int)

                self.left_eye_smoothed = self.alpha * self.left_eye_position + (
                        1 - self.alpha) * self.left_eye_smoothed
                self.right_eye_smoothed = self.alpha * self.right_eye_position + (
                        1 - self.alpha) * self.right_eye_smoothed

                cv2.putText(frame,
                            f"Smoothed Left Eye: ({int(self.left_eye_smoothed[0])}, {int(self.left_eye_smoothed[1])})",
                            (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
                cv2.putText(frame,
                            f"Smoothed Right Eye: ({int(self.right_eye_smoothed[0])}, {int(self.right_eye_smoothed[1])})",
                            (50, 80),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

                cv2.polylines(frame, [left_eye], isClosed=True, color=(0, 255, 0), thickness=2)
                cv2.polylines(frame, [right_eye], isClosed=True, color=(0, 255, 0), thickness=2)

            resized_img = cv2.resize(frame, (1000, 700))
            cv2.imshow('Facial emotion analysis ', resized_img)

            if cv2.waitKey(10) == ord('q'):
                self.running = False

    def get_current_emotion(self):
        return self.current_emotion

    def get_left_eye_position(self):
        return self.left_eye_position

    def get_right_eye_position(self):
        return self.right_eye_position

    def __del__(self):
        self.cap.release()
        cv2.destroyAllWindows()


class SpeechRecognizer:
    def __init__(self):
        self.model = Model(os.path.abspath("data/vosk-model-en-us-0.22-lgraph"))
        self.recognizer = KaldiRecognizer(self.model, 16000)
        self.target_words = ["left", "right", "button"]  # List of target words
        self._audio_queue = None
        self._recognition_thread = None
        self._recording = False

    @staticmethod
    def list_usable_microphones():
        """Lists information about usable microphones connected to system."""
        p = pyaudio.PyAudio()
        device_count = p.get_device_count()

        usable_mics = []
        for i in range(device_count):
            info = p.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:  # Check if it has input channels (microphone)
                # Try opening a stream with this device to verify usability
                try:
                    stream = p.open(format=pyaudio.paInt16,
                                    channels=1,
                                    rate=16000,
                                    input=True,
                                    input_device_index=i,
                                    frames_per_buffer=1024)
                    stream.close()  # Immediately close the stream
                    usable_mics.append(f"Device {i}: {info['name']}")
                except IOError:
                    # Device opening failed, likely not a usable microphone
                    pass

        p.terminate()
        return usable_mics

    def start_recognition(self):
        """Starts audio recording and speech recognition in separate threads."""
        self._audio_queue = Queue()
        self._recognition_thread = Thread(target=self._recognize_speech,args=(self._audio_queue,))
        self._recognition_thread.start()

        # Start recording audio in a separate thread
        record_thread = Thread(target=self._record_audio, args=())
        record_thread.daemon = True  # Set as daemon for automatic termination on exit
        record_thread.start()
        self._recording = True

    def end_recognition(self):
        """Stops the audio recording and recognition threads."""
        if self._recording:
            self._recording = False
        # Wait for thread to finish
        self._recognition_thread.join()

    def _record_audio(self):
        """Records audio from microphone and puts it into audio queue."""
        p = pyaudio.PyAudio()
        stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=1024)
        stream.start_stream()

        while self._recognition_thread.is_alive():
            data = stream.read(1024)
            self._audio_queue.put(data)

        stream.stop_stream()
        stream.close()
        p.terminate()

    def _recognize_speech(self, audio_queue):
        while True:
            data = audio_queue.get()
            if self.recognizer.AcceptWaveform(data):
                text = self.recognizer.Result()
                try:
                    phrase = text[14:-3].lower()  # Get phrase in lowercase
                    # Check for any target word within the phrase
                    for word in self.target_words:
                        if word in phrase:
                            print(f"{word}")  # Print the first matching target word
                            break  # Exit the loop after finding a match
                except IndexError:
                    continue  # Skip processing if no words found


# Example usage
if __name__ == "__main__":
    recognizer = SpeechRecognizer()
    tracker = EmotionEyeTracker()
    tracker.start_tracking()
    recognizer.start_recognition()

