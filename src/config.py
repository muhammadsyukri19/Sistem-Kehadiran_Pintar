# Configuration settings for the Smart Attendance System

DATABASE_URI = 'sqlite:///attendance_system.db'  # Database connection string
MODEL_PATH = 'models/trained_model.pkl'  # Path to the trained model
FACE_CASCADE_PATH = 'cascades/haarcascade_frontalface_default.xml'  # Path to the Haar cascade for face detection
EYE_CASCADE_PATH = 'cascades/haarcascade_eye.xml'  # Path to the Haar cascade for eye detection
STUDENT_PHOTOS_DIR = 'data/student_photos/'  # Directory containing student photos
ATTENDANCE_LOGS_DIR = 'data/attendance_logs/'  # Directory for attendance logs
TRAINING_DATA_DIR = 'data/training/'  # Directory for training images
LOGGING_LEVEL = 'INFO'  # Logging level for the application