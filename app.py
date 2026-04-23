from flask import Flask, request, jsonify
from flask_cors import CORS  # Add this import
import sqlite3
from datetime import datetime
from functools import wraps

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Database helper
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Audit logging function
def log_access(patient_id, role, action="VIEWED"):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO AuditLog (patient_id, accessed_by, timestamp, action) VALUES (?, ?, ?, ?)",
            (patient_id, role, datetime.now().isoformat(), action)
        )
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Audit log error: {e}")

# Role-based access decorator
def require_role(allowed_roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            role = request.headers.get("role", "GUEST")
            if role not in allowed_roles:
                return jsonify({"error": f"Forbidden: {role} cannot access this resource"}), 403
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# Helper to filter clinical_notes based on role
def filter_clinical_notes(patient_data, role):
    if role != "DOCTOR":
        patient_data["clinical_notes"] = "[REDACTED - Doctor access only]"
    return patient_data

# ============ API ENDPOINTS ============

# GET / - Root endpoint
@app.route('/', methods=['GET'])
def root():
    return jsonify({
        "message": "🏥 Secure Healthcare API",
        "version": "1.0",
        "endpoints": {
            "GET /patients": "Get all patients",
            "GET /patients/<id>": "Get single patient",
            "POST /patients": "Create new patient",
            "GET /audit": "View audit logs (DOCTOR only)",
            "GET /audit/patient/<id>": "View logs for specific patient (DOCTOR only)"
        },
        "security": {
            "role_header": "Add 'role: DOCTOR' or 'role: NURSE' to headers",
            "clinical_notes": "Only visible to DOCTOR role",
            "audit_logging": "Every access is logged"
        }
    }), 200

# GET /patients - Get all patients
@app.route('/patients', methods=['GET'])
def get_all_patients():
    role = request.headers.get("role", "GUEST")
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM PatientRecord")
    patients = cursor.fetchall()
    conn.close()
    
    patients_list = []
    for patient in patients:
        patient_dict = dict(patient)
        if role != "DOCTOR":
            patient_dict["clinical_notes"] = "[REDACTED - Doctor access only]"
        patients_list.append(patient_dict)
        log_access(patient_dict["id"], role, "VIEWED_ALL")
    
    return jsonify({
        "role": role,
        "count": len(patients_list),
        "patients": patients_list
    }), 200

# GET /patients/<id> - Get single patient
@app.route('/patients/<int:patient_id>', methods=['GET'])
def get_patient(patient_id):
    role = request.headers.get("role", "GUEST")
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM PatientRecord WHERE id = ?", (patient_id,))
    patient = cursor.fetchone()
    conn.close()
    
    if not patient:
        return jsonify({"error": "Patient not found"}), 404
    
    patient_dict = dict(patient)
    patient_dict = filter_clinical_notes(patient_dict, role)
    
    log_access(patient_id, role, "VIEWED")
    
    return jsonify({
        "role": role,
        "patient": patient_dict
    }), 200

# POST /patients - Create new patient
@app.route('/patients', methods=['POST'])
@require_role(["DOCTOR", "NURSE"])
def create_patient():
    role = request.headers.get("role")
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    required = ['name', 'age', 'gender']
    if not all(k in data for k in required):
        return jsonify({"error": "Missing required fields. Need: name, age, gender"}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO PatientRecord (name, age, gender, appointment_status, clinical_notes)
        VALUES (?, ?, ?, ?, ?)
    ''', (data['name'], data['age'], data['gender'], 
          data.get('appointment_status', 'Pending'),
          data.get('clinical_notes', '')))
    
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    
    log_access(new_id, role, "CREATED")
    
    return jsonify({
        "message": "Patient created successfully",
        "id": new_id,
        "created_by": role
    }), 201

# GET /audit - View all audit logs (DOCTOR only)
@app.route('/audit', methods=['GET'])
@require_role(["DOCTOR"])
def get_audit_logs():
    role = request.headers.get("role")
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM AuditLog ORDER BY timestamp DESC")
    logs = cursor.fetchall()
    conn.close()
    
    logs_list = [dict(log) for log in logs]
    return jsonify({
        "role": role,
        "total_logs": len(logs_list),
        "audit_logs": logs_list
    }), 200

# GET /audit/patient/<id> - View logs for specific patient (DOCTOR only)
@app.route('/audit/patient/<int:patient_id>', methods=['GET'])
@require_role(["DOCTOR"])
def get_patient_audit(patient_id):
    role = request.headers.get("role")
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM AuditLog WHERE patient_id = ? ORDER BY timestamp DESC", (patient_id,))
    logs = cursor.fetchall()
    conn.close()
    
    logs_list = [dict(log) for log in logs]
    return jsonify({
        "patient_id": patient_id,
        "role": role,
        "total_logs": len(logs_list),
        "audit_logs": logs_list
    }), 200

if __name__ == '__main__':
    print("🚀 Starting Secure Healthcare API Server...")
    print("📍 Server running at: http://localhost:5000")
    print("🔐 Role-based access control enabled")
    print("📝 Audit logging active")
    print("🌐 CORS enabled - Web interface can connect")
    app.run(debug=True, port=5000)