from flask import Flask, request, jsonify
from detection.face_detector import FaceDetector
from detection.eye_detector import EyeDetector
from recognition.face_recognizer import FaceRecognizer
from database.db_manager import DBManager
from database.student_records import StudentRecords
import cv2

app = Flask(__name__)

# Initialize components
face_detector = FaceDetector()
eye_detector = EyeDetector()
face_recognizer = FaceRecognizer()
db_manager = DBManager()
student_records = StudentRecords()

@app.route('/register', methods=['POST'])
def register_student():
    data = request.json
    student_id = data['student_id']
    student_name = data['student_name']
    photo = request.files['photo']
    
    # Save student photo and register in the database
    student_records.add_student(student_id, student_name, photo)
    return jsonify({"message": "Student registered successfully!"}), 201

@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    data = request.json
    student_id = data['student_id']
    image = request.files['image']
    
    # Process the image and mark attendance
    img = cv2.imdecode(np.frombuffer(image.read(), np.uint8), cv2.IMREAD_COLOR)
    faces = face_detector.detect_faces(img)
    
    if faces:
        recognized_id = face_recognizer.recognize(img)
        if recognized_id == student_id:
            student_records.mark_attendance(student_id)
            return jsonify({"message": "Attendance marked successfully!"}), 200
    return jsonify({"message": "Face not recognized!"}), 404

@app.route('/attendance_report', methods=['GET'])
def attendance_report():
    records = student_records.get_attendance_records()
    return jsonify(records), 200

if __name__ == '__main__':
    app.run(debug=True)