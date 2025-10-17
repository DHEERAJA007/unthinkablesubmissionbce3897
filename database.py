import sqlite3
from datetime import datetime

class SymptomDatabase:
    def __init__(self, db_name='symptom_checker.db'):
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        # Create consultations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS consultations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symptoms TEXT NOT NULL,
                conditions TEXT NOT NULL,
                recommendations TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Create feedback table (optional)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                consultation_id INTEGER,
                rating INTEGER,
                comments TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (consultation_id) REFERENCES consultations (id)
            )
        ''')

        conn.commit()
        conn.close()

    def save_consultation(self, symptoms, conditions, recommendations):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO consultations (symptoms, conditions, recommendations)
            VALUES (?, ?, ?)
        ''', (symptoms, conditions, recommendations))

        consultation_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return consultation_id

    def get_consultation_history(self, limit=10):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, symptoms, conditions, recommendations, timestamp
            FROM consultations
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (limit,))

        consultations = []
        for row in cursor.fetchall():
            consultations.append({
                'id': row[0],
                'symptoms': row[1],
                'conditions': row[2],
                'recommendations': row[3],
                'timestamp': row[4]
            })

        conn.close()
        return consultations

    def save_feedback(self, consultation_id, rating, comments):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO feedback (consultation_id, rating, comments)
            VALUES (?, ?, ?)
        ''', (consultation_id, rating, comments))

        conn.commit()
        conn.close()
