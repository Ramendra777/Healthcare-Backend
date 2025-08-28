# Healthcare Backend API

A comprehensive Django REST API system for managing healthcare data including patients, doctors, and their relationships.

## Features

- JWT Authentication with registration and login
- Patient management (CRUD operations)
- Doctor management (CRUD operations)
- Patient-Doctor mapping system
- PostgreSQL database integration
- Comprehensive error handling and validation
- Pagination support
- Permission-based access control

## Technology Stack

- **Backend Framework**: Django 4.2, Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Language**: Python 3.8+

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- PostgreSQL database
- pip (Python package manager)

### 2. Installation

```bash
# Clone the repository
git clone <repository-url>
cd healthcare-backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup

Create a PostgreSQL database and update the environment variables:

```bash
# Copy environment template
cp .env.example .env
```

Update the `.env` file with your database credentials:
```
SECRET_KEY=your-very-secret-key-here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```

### 4. Run Migrations

```bash
# Create and apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

### 5. Start the Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Authentication

#### Register User
```http
POST /api/auth/register/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "password_confirm": "securepassword123"
}
```

#### Login User
```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

### Patient Management

#### Create Patient
```http
POST /api/patients/create/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Jane Smith",
  "email": "jane@example.com",
  "phone": "1234567890",
  "date_of_birth": "1990-05-15",
  "gender": "F",
  "address": "123 Main St, City, State",
  "emergency_contact": "John Smith",
  "emergency_phone": "0987654321",
  "medical_history": "No major issues",
  "allergies": "None known"
}
```

#### Get All Patients
```http
GET /api/patients/
Authorization: Bearer <access_token>
```

#### Get Patient Details
```http
GET /api/patients/<patient_id>/
Authorization: Bearer <access_token>
```

#### Update Patient
```http
PUT /api/patients/<patient_id>/update/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "phone": "9876543210",
  "address": "456 New Address"
}
```

#### Delete Patient
```http
DELETE /api/patients/<patient_id>/delete/
Authorization: Bearer <access_token>
```

### Doctor Management

#### Create Doctor
```http
POST /api/doctors/create/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Dr. Sarah Johnson",
  "email": "sarah@hospital.com",
  "phone": "1234567890",
  "specialization": "Cardiology",
  "qualification": "MD, FACC",
  "experience_years": 15,
  "gender": "F",
  "address": "Medical Center, City",
  "consultation_fee": "200.00",
  "availability": "Mon-Fri: 9AM-5PM",
  "bio": "Experienced cardiologist"
}
```

#### Get All Doctors
```http
GET /api/doctors/
Authorization: Bearer <access_token>
```

#### Get Doctor Details
```http
GET /api/doctors/<doctor_id>/
Authorization: Bearer <access_token>
```

#### Update Doctor
```http
PUT /api/doctors/<doctor_id>/update/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "consultation_fee": "250.00",
  "availability": "Mon-Fri: 8AM-6PM"
}
```

#### Delete Doctor
```http
DELETE /api/doctors/<doctor_id>/delete/
Authorization: Bearer <access_token>
```

### Patient-Doctor Mapping

#### Assign Doctor to Patient
```http
POST /api/mappings/create/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "patient": 1,
  "doctor": 2,
  "notes": "Primary care physician",
  "is_primary": true
}
```

#### Get All Mappings
```http
GET /api/mappings/
Authorization: Bearer <access_token>
```

#### Get Patient's Doctors
```http
GET /api/mappings/<patient_id>/doctors/
Authorization: Bearer <access_token>
```

#### Update Mapping
```http
PUT /api/mappings/<mapping_id>/update/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "notes": "Updated notes",
  "is_primary": false
}
```

#### Remove Doctor from Patient
```http
DELETE /api/mappings/<mapping_id>/delete/
Authorization: Bearer <access_token>
```

## Response Format

All API responses follow this format:

### Success Response
```json
{
  "message": "Operation successful",
  "data": { ... }
}
```

### Error Response
```json
{
  "error": "Error type",
  "message": "Error description",
  "details": { ... }
}
```

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. After logging in, include the access token in the Authorization header:

```
Authorization: Bearer <access_token>
```

Access tokens expire after 60 minutes. Use the refresh token to get a new access token.


## Pagination

List endpoints support pagination with the following parameters:
- `page`: Page number (default: 1)
- `page_size`: Number of items per page (default: 10, max: 50)

## Testing

Use tools like Postman, Insomnia, or curl to test the API endpoints. Make sure to:

1. Register a user first
2. Login to get access tokens
3. Include the Bearer token in subsequent requests
4. Test all CRUD operations
5. Verify error handling with invalid data

## Security Features

- JWT-based authentication
- Password validation
- CORS protection
- SQL injection protection (Django ORM)
- Input validation and sanitization
- Environment-based configuration