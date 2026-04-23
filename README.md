# 🏥 Secure Healthcare Backend - HIPAA-Inspired Patient Record API

## 📋 Overview

A production-ready healthcare API demonstrating enterprise-grade security patterns including Role-Based Access Control (RBAC), data isolation for sensitive clinical notes, and comprehensive audit logging.

## 🎯 Security Features Demonstrated

### 1. Identity & Access Management (IAM)
- **Role-Based Access Control**: DOCTOR vs NURSE/ADMIN roles
- **Principle of Least Privilege**: Users only get minimum necessary access
- **Header-based authentication** (easily replaceable with JWT/OAuth2)

### 2. Data Isolation & Protection
- **Sensitive Field Protection**: `clinical_notes` automatically redacted for non-DOCTOR roles
- **API-level filtering**: Data never reaches unauthorized users
- **Defense in depth**: Multiple protection layers

### 3. Audit Trail & Compliance
- **Complete observability**: Every access attempt logged
- **Forensic readiness**: Timestamp, user role, patient ID, action type
- **HIPAA-aligned**: Meets requirements for PHI access tracking

## 🚀 Quick Start

# Secure Healthcare Backend – Setup & Usage Guide

## Project Files
- `requirements.txt` – Python dependencies  
- `init_db.py` – Database initialization script  
- `app.py` – Main Flask application  
- `test_interface.html` – Web testing interface  

---
### Installation
## Install Dependencies

### Option 1: Using requirements.txt
```bash
pip install -r requirements.txt
```

### Option 2: Manual install
```bash
pip install Flask flask-cors
```

---

## Initialize Database
```bash
python init_db.py
```

---

## Start the Server
```bash
python app.py
```

---

## Open Web Interface
1. Open File Explorer  
2. Navigate to your project folder  
3. Double-click `dashboard.html`  
4. The interface will open in your browser  

---

## Using curl Commands (PowerShell)

### As DOCTOR (Full Access)
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/patients/1" -Headers @{role="DOCTOR"} | ConvertTo-Json -Depth 10
```

### As NURSE (Redacted Access)
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/patients/1" -Headers @{role="NURSE"} | ConvertTo-Json -Depth 10
```

### Get All Patients
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/patients" -Headers @{role="DOCTOR"} | ConvertTo-Json -Depth 10
```

### View Audit Logs
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/audit" -Headers @{role="DOCTOR"} | ConvertTo-Json -Depth 10
```

### Create New Patient
```powershell
$body = @{
    name = "Test Patient"
    age = 35
    gender = "Male"
    clinical_notes = "Annual checkup - all vitals normal"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/patients" -Method POST -Headers @{role="DOCTOR"} -Body $body -ContentType "application/json"
```
