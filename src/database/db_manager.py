class DBManager:
    def __init__(self, db_path):
        self.db_path = db_path
        self.connection = None

    def connect(self):
        import sqlite3
        self.connection = sqlite3.connect(self.db_path)

    def close(self):
        if self.connection:
            self.connection.close()

    def create_table(self):
        query = '''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            photo_path TEXT NOT NULL,
            attendance_date TEXT NOT NULL
        )
        '''
        cursor = self.connection.cursor()
        cursor.execute(query)
        self.connection.commit()

    def add_student(self, name, photo_path, attendance_date):
        query = '''
        INSERT INTO students (name, photo_path, attendance_date)
        VALUES (?, ?, ?)
        '''
        cursor = self.connection.cursor()
        cursor.execute(query, (name, photo_path, attendance_date))
        self.connection.commit()

    def get_students(self):
        query = 'SELECT * FROM students'
        cursor = self.connection.cursor()
        cursor.execute(query)
        return cursor.fetchall()

    def clear_attendance(self):
        query = 'DELETE FROM students'
        cursor = self.connection.cursor()
        cursor.execute(query)
        self.connection.commit()