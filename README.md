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

### Installation

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Initialize database
python init_db.py

# 3. Start server
python app.py