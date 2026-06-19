# Invoice Management System

## Project Overview

Invoice Management System is a FastAPI-based backend application that helps businesses manage customers, invoices, and payments efficiently.

The application supports invoice creation, payment tracking, customer management, JWT authentication, background email notifications, database migrations, API versioning, and Docker deployment.

---

## Features

### Authentication
- User Registration
- User Login
- JWT Token Authentication

### Customer Management
- Create Customer
- View Customer
- List Customers

### Invoice Management
- Create Invoice
- View Invoice
- List Invoices
- Invoice Status Tracking

### Payment Management
- Pay Invoice
- Payment History
- Multiple Payment Methods

### Relationships
- Customer → Many Invoices
- Invoice → Many Payments

### Background Tasks
- Send Email After Successful Payment

### Production Features
- Logging
- CORS Middleware
- Environment Variables
- Docker Support
- API Versioning (/api/v1)

### Database
- SQLAlchemy ORM
- SQLite Database
- Alembic Migration

---

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Alembic
- Docker

---

## Project Structure

```text
Invoice_management_system/
│
├── alembic/
│
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── logger.py
│   │   ├── security.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── customer.py
│   │   ├── invoice.py
│   │   └── payment.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   ├── customer.py
│   │   ├── invoices.py
│   │   └── payments.py
│   │
│   ├── schemas/
│   ├── services/
│   ├── tests/
│   │
│   ├── database.py
│   └── main.py
│
├── .env
├── .gitignore
├── alembic.ini
├── Dockerfile
├── requirements.txt
├── README.md
└── invoice.db
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Invoice_management_system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Authentication

| Method | Endpoint |
|----------|----------|
| POST | /api/v1/register |
| POST | /api/v1/login |

### Customers

| Method | Endpoint |
|----------|----------|
| POST | /api/v1/customers |
| GET | /api/v1/customers |

### Invoices

| Method | Endpoint |
|----------|----------|
| POST | /api/v1/invoices |
| GET | /api/v1/invoices/all |
| GET | /api/v1/invoices/{id} |

### Payments

| Method | Endpoint |
|----------|----------|
| POST | /api/v1/payments/pay/{invoice_id} |
| GET | /api/v1/payments |

---

## Background Task Example

After successful payment:

```text
Payment successful!
Email sent to customer@example.com for Invoice #1
```

---

## Docker

Build Image

```bash
docker build -t invoice-management .
```

Run Container

```bash
docker run -p 8000:8000 invoice-management
```

---

## Testing

```bash
pytest
```

---

## Author

Bharath G