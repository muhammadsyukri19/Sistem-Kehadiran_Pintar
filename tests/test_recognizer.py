import unittest
from src.recognition.face_recognizer import FaceRecognizer
from src.database.student_records import StudentRecords

class TestFaceRecognizer(unittest.TestCase):

    def setUp(self):
        self.recognizer = FaceRecognizer()
        self.student_records = StudentRecords()

    def test_recognize_face(self):
        test_image_path = 'data/student_photos/test_student.jpg'
        recognized_student = self.recognizer.recognize(test_image_path)
        self.assertIsNotNone(recognized_student)
        self.assertIn(recognized_student, self.student_records.get_all_students())

    def test_recognize_face_invalid(self):
        test_image_path = 'data/student_photos/unknown.jpg'
        recognized_student = self.recognizer.recognize(test_image_path)
        self.assertIsNone(recognized_student)

    def test_feature_extraction(self):
        test_image_path = 'data/student_photos/test_student.jpg'
        features = self.recognizer.extract_features(test_image_path)
        self.assertIsNotNone(features)
        self.assertTrue(len(features) > 0)

if __name__ == '__main__':
    unittest.main()