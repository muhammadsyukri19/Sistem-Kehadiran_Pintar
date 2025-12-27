# Smart Attendance System

This project implements a Smart Attendance System using face recognition techniques based on computer vision. The system is designed to automate the attendance process by recognizing students' faces and logging their attendance.

## Project Structure

```
smart-attendance-system
├── src
│   ├── detection
│   │   ├── __init__.py
│   │   ├── face_detector.py
│   │   └── eye_detector.py
│   ├── recognition
│   │   ├── __init__.py
│   │   ├── face_recognizer.py
│   │   └── feature_extractor.py
│   ├── database
│   │   ├── __init__.py
│   │   ├── db_manager.py
│   │   └── student_records.py
│   ├── utils
│   │   ├── __init__.py
│   │   ├── image_processor.py
│   │   └── logger.py
│   ├── app.py
│   └── config.py
├── cascades
│   ├── haarcascade_frontalface_default.xml
│   └── haarcascade_eye.xml
├── data
│   ├── training
│   ├── attendance_logs
│   └── student_photos
├── models
│   └── trained_model.pkl
├── tests
│   ├── __init__.py
│   ├── test_detector.py
│   └── test_recognizer.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Features

- **Face Detection**: Utilizes Haar cascades to detect faces in images.
- **Eye Detection**: Detects eyes within the detected face region.
- **Face Recognition**: Recognizes faces and matches them against a database of student photos.
- **Attendance Logging**: Automatically logs attendance based on recognized faces.
- **Database Management**: Manages student records and attendance logs.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd smart-attendance-system
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up the database and ensure the necessary directories for training images and attendance logs are created.

## Usage

1. Run the application:
   ```
   python src/app.py
   ```

2. The application will start, and you can access the attendance system through the provided interface.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.