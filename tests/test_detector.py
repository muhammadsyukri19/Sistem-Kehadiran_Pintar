import unittest
import cv2
from src.detection.face_detector import FaceDetector
from src.detection.eye_detector import EyeDetector

class TestFaceAndEyeDetector(unittest.TestCase):

    def setUp(self):
        self.face_detector = FaceDetector()
        self.eye_detector = EyeDetector()
        self.test_image_path = 'data/student_photos/test_image.jpg'  # Update with a valid test image path

    def test_face_detection(self):
        image = cv2.imread(self.test_image_path)
        faces = self.face_detector.detect_faces(image)
        self.assertIsInstance(faces, list)
        self.assertGreater(len(faces), 0, "No faces detected in the test image.")

    def test_eye_detection(self):
        image = cv2.imread(self.test_image_path)
        faces = self.face_detector.detect_faces(image)
        self.assertGreater(len(faces), 0, "No faces detected, cannot test eye detection.")
        
        for (x, y, w, h) in faces:
            roi = image[y:y+h, x:x+w]
            eyes = self.eye_detector.detect_eyes(roi)
            self.assertIsInstance(eyes, list)
            self.assertGreater(len(eyes), 0, "No eyes detected in the face region.")

if __name__ == '__main__':
    unittest.main()