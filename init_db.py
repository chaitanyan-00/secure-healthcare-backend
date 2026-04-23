import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Patient Records Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS PatientRecord (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            appointment_status TEXT DEFAULT 'Pending',
            clinical_notes TEXT
        )
    ''')

    # Audit Log Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS AuditLog (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            accessed_by TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            action TEXT NOT NULL,
            FOREIGN KEY (patient_id) REFERENCES PatientRecord(id)
        )
    ''')

    # Insert sample patients
    sample_patients = [
        ('John Doe', 45, 'Male', 'Completed', 'Patient has history of hypertension. Prescribed Lisinopril 10mg.'),
        ('Jane Smith', 32, 'Female', 'Confirmed', 'Routine checkup. All vitals normal. No acute distress.'),
        ('Bob Johnson', 67, 'Male', 'Pending', 'Complains of chest pain. Needs ECG and cardiology referral.'),
        ('Sarah Williams', 28, 'Female', 'Completed', 'Prenatal checkup. Baby heartbeat strong. Due date: August 15.'),
        ('Michael Brown', 52, 'Male', 'Confirmed', 'Diabetes Type 2. Prescribed Metformin 500mg. Follow-up in 3 months.')
    ]

    cursor.executemany('''
        INSERT OR IGNORE INTO PatientRecord (name, age, gender, appointment_status, clinical_notes)
        VALUES (?, ?, ?, ?, ?)
    ''', sample_patients)

    conn.commit()
    conn.close()
    print("✅ Database initialized with sample data and audit log table.")

if __name__ == '__main__':
    init_db()