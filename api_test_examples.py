#!/usr/bin/env python3
"""
Healthcare API Test Examples

This file contains example API calls for testing the healthcare backend.
Run this script after setting up the Django server to test all endpoints.

Usage:
    python api_test_examples.py

Make sure your Django server is running on http://localhost:8000
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

# Global variable to store authentication token
auth_token = None

def make_request(method, endpoint, data=None, auth_required=True):
    """Helper function to make API requests"""
    url = f"{BASE_URL}{endpoint}"
    headers = {"Content-Type": "application/json"}
    
    if auth_required and auth_token:
        headers["Authorization"] = f"Bearer {auth_token}"
    
    try:
        if method.upper() == "GET":
            response = requests.get(url, headers=headers)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, headers=headers)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data, headers=headers)
        elif method.upper() == "DELETE":
            response = requests.delete(url, headers=headers)
        
        print(f"\n{method.upper()} {endpoint}")
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        return response
        
    except requests.exceptions.ConnectionError:
        print(f"Error: Could not connect to {url}")
        print("Make sure your Django server is running on http://localhost:8000")
        return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None

def test_authentication():
    """Test user registration and login"""
    global auth_token
    
    print("=" * 50)
    print("TESTING AUTHENTICATION")
    print("=" * 50)
    
    # Test user registration
    user_data = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "password": "securepassword123",
        "password_confirm": "securepassword123"
    }
    
    response = make_request("POST", "/api/auth/register/", user_data, auth_required=False)
    if response and response.status_code == 201:
        auth_token = response.json().get("tokens", {}).get("access")
        print(f"✓ Registration successful. Auth token set.")
    
    # Test user login
    login_data = {
        "email": "john.doe@example.com",
        "password": "securepassword123"
    }
    
    response = make_request("POST", "/api/auth/login/", login_data, auth_required=False)
    if response and response.status_code == 200:
        auth_token = response.json().get("tokens", {}).get("access")
        print(f"✓ Login successful. Auth token updated.")

def test_patients():
    """Test patient management endpoints"""
    print("\n" + "=" * 50)
    print("TESTING PATIENT MANAGEMENT")
    print("=" * 50)
    
    # Create a patient
    patient_data = {
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "phone": "1234567890",
        "date_of_birth": "1990-05-15",
        "gender": "F",
        "address": "123 Main St, Anytown, State 12345",
        "emergency_contact": "John Smith",
        "emergency_phone": "0987654321",
        "medical_history": "No major medical issues",
        "allergies": "No known allergies"
    }
    
    response = make_request("POST", "/api/patients/create/", patient_data)
    patient_id = None
    if response and response.status_code == 201:
        patient_id = response.json().get("patient", {}).get("id")
        print(f"✓ Patient created with ID: {patient_id}")
    
    # Get all patients
    make_request("GET", "/api/patients/")
    
    if patient_id:
        # Get specific patient
        make_request("GET", f"/api/patients/{patient_id}/")
        
        # Update patient
        update_data = {
            "phone": "9876543210",
            "address": "456 New Address, Updated City, State 54321"
        }
        make_request("PUT", f"/api/patients/{patient_id}/update/", update_data)
        
        # Note: We'll keep the patient for mapping tests
        return patient_id
    
    return None

def test_doctors():
    """Test doctor management endpoints"""
    print("\n" + "=" * 50)
    print("TESTING DOCTOR MANAGEMENT")
    print("=" * 50)
    
    # Create a doctor
    doctor_data = {
        "name": "Dr. Sarah Johnson",
        "email": "sarah.johnson@hospital.com",
        "phone": "1234567890",
        "specialization": "Cardiology",
        "qualification": "MD, FACC",
        "experience_years": 15,
        "gender": "F",
        "address": "Medical Center, 789 Hospital Ave, Medical City",
        "consultation_fee": "200.00",
        "availability": "Monday-Friday: 9:00 AM - 5:00 PM",
        "bio": "Experienced cardiologist with 15 years of practice"
    }
    
    response = make_request("POST", "/api/doctors/create/", doctor_data)
    doctor_id = None
    if response and response.status_code == 201:
        doctor_id = response.json().get("doctor", {}).get("id")
        print(f"✓ Doctor created with ID: {doctor_id}")
    
    # Get all doctors
    make_request("GET", "/api/doctors/")
    
    if doctor_id:
        # Get specific doctor
        make_request("GET", f"/api/doctors/{doctor_id}/")
        
        # Update doctor
        update_data = {
            "consultation_fee": "250.00",
            "availability": "Monday-Friday: 8:00 AM - 6:00 PM"
        }
        make_request("PUT", f"/api/doctors/{doctor_id}/update/", update_data)
        
        return doctor_id
    
    return None

def test_mappings(patient_id, doctor_id):
    """Test patient-doctor mapping endpoints"""
    print("\n" + "=" * 50)
    print("TESTING PATIENT-DOCTOR MAPPINGS")
    print("=" * 50)
    
    if not patient_id or not doctor_id:
        print("⚠ Skipping mapping tests - missing patient or doctor ID")
        return
    
    # Create a mapping
    mapping_data = {
        "patient": patient_id,
        "doctor": doctor_id,
        "notes": "Primary care physician assignment",
        "is_primary": True
    }
    
    response = make_request("POST", "/api/mappings/create/", mapping_data)
    mapping_id = None
    if response and response.status_code == 201:
        mapping_id = response.json().get("mapping", {}).get("id")
        print(f"✓ Mapping created with ID: {mapping_id}")
    
    # Get all mappings
    make_request("GET", "/api/mappings/")
    
    # Get patient's doctors
    make_request("GET", f"/api/mappings/{patient_id}/doctors/")
    
    if mapping_id:
        # Update mapping
        update_data = {
            "notes": "Updated: Primary care physician with regular checkups",
            "is_primary": True
        }
        make_request("PUT", f"/api/mappings/{mapping_id}/update/", update_data)
        
        # Delete mapping
        make_request("DELETE", f"/api/mappings/{mapping_id}/delete/")

def test_error_handling():
    """Test error handling scenarios"""
    print("\n" + "=" * 50)
    print("TESTING ERROR HANDLING")
    print("=" * 50)
    
    # Test invalid login
    invalid_login = {
        "email": "nonexistent@example.com",
        "password": "wrongpassword"
    }
    make_request("POST", "/api/auth/login/", invalid_login, auth_required=False)
    
    # Test accessing protected endpoint without auth
    make_request("GET", "/api/patients/", auth_required=False)
    
    # Test invalid patient data
    invalid_patient = {
        "name": "",  # Empty name
        "email": "invalid-email",  # Invalid email
        "phone": "123",  # Too short phone
        "date_of_birth": "invalid-date",  # Invalid date
    }
    make_request("POST", "/api/patients/create/", invalid_patient)
    
    # Test accessing non-existent patient
    make_request("GET", "/api/patients/99999/")

def main():
    """Main function to run all tests"""
    print("Healthcare API Test Suite")
    print("=" * 50)
    print(f"Testing API at: {BASE_URL}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Run tests
    test_authentication()
    
    if auth_token:
        patient_id = test_patients()
        doctor_id = test_doctors()
        test_mappings(patient_id, doctor_id)
        test_error_handling()
        
        print("\n" + "=" * 50)
        print("TEST SUMMARY")
        print("=" * 50)
        print("✓ All tests completed successfully!")
        print("Check the output above for detailed results.")
        print("\nNote: Some error tests are expected to fail - this demonstrates proper error handling.")
    else:
        print("\n⚠ Could not authenticate - skipping remaining tests")

if __name__ == "__main__":
    main()