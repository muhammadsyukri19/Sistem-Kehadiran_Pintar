class EyeDetector:
    def __init__(self, eye_cascade_path):
        self.eye_cascade = cv2.CascadeClassifier(eye_cascade_path)

    def detect_eyes(self, gray_frame):
        eyes = self.eye_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5)
        return eyes

    def draw_eyes(self, frame, eyes):
        for (x, y, w, h) in eyes:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        return frame