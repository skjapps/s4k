# ML
import cv2
import dlib
import numpy as np
from keras.models import model_from_json
from keras.preprocessing import image
# others
import sys
import threading


class EmotionEyeTracker:
    def __init__(self, webcam_selection=0):
        self.motion_thread = None
        self.model = model_from_json(open("assets/accessibility/fer.json", "r").read())
        self.model.load_weights('assets/accessibility/fer.h5')
        self.face_haar_cascade = cv2.CascadeClassifier('assets/accessibility/haarcascade_frontalface_default.xml')
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor("assets/accessibility/shape_predictor_68_face_landmarks.dat")
        self.cap = cv2.VideoCapture(webcam_selection)
        self.alpha = 0.2
        self.left_eye_smoothed = np.zeros(2, dtype=np.float32)
        self.right_eye_smoothed = np.zeros(2, dtype=np.float32)
        self.current_emotion = None
        self.left_eye_position = None
        self.right_eye_position = None
        self.quit = False

    def run(self):
        while True:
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

                # Suppress verbose output
                with open('nul', 'w') as f:
                    oldstdout = sys.stdout
                    sys.stdout = f
                    predictions = self.model.predict(img_pixels, verbose=0)
                    sys.stdout = oldstdout

                predictions = self.model.predict(img_pixels)
                max_index = np.argmax(predictions[0])
                emotions = ('angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral')
                self.current_emotion = emotions[max_index]

                cv2.putText(frame, self.current_emotion, (int(x), int(y)), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            for face in faces:
                landmarks = self.predictor(gray, face)
                left_eye = np.array([(landmarks.part(i).x, landmarks.part(i).y) for i in range(36, 42)], dtype=np.int32)
                right_eye = np.array([(landmarks.part(i).x, landmarks.part(i).y) for i in range(42, 48)],
                                     dtype=np.int32)
                self.left_eye_position = np.mean(left_eye, axis=0).astype(int)
                self.right_eye_position = np.mean(right_eye, axis=0).astype(int)

                self.left_eye_smoothed = self.alpha * self.left_eye_position + (1 - self.alpha) * self.left_eye_smoothed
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
                break

    def get_current_emotion(self):
        return self.current_emotion

    def get_left_eye_position(self):
        return self.left_eye_position

    def get_right_eye_position(self):
        return self.right_eye_position

    def exit(self):
        self.cap.release()
        cv2.destroyAllWindows()
        self.quit = True
        if self.motion_thread and self.motion_thread.is_alive():
            # Wait for the recognition thread to finish
            self.motion_thread.join()
        sys.exit()


# Example usage:
if __name__ == "__main__":
    tracker = EmotionEyeTracker()
    tracker.run()
