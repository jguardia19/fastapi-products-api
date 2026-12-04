
# FastAPI Products API

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Overview

A RESTful API built with Python and FastAPI for user
authentication and product management.

This project demonstrates backend development practices,
including layered architecture, database migrations,
data validation, secure password hashing, and JWT-based
authentication.

The project is designed as a practical learning and
professional portfolio initiative.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.12 | Programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| MySQL | Relational database |
| SQLAlchemy | Object-relational mapping |
| PyMySQL | MySQL database driver |
| Pydantic | Data validation and serialization |
| Pydantic Settings | Environment configuration |
| Alembic | Database migrations |
| PyJWT | JWT authentication |
| Argon2 | Password hashing |
| Swagger UI | Interactive API documentation |
| Postman | API testing |

## Architecture

The application follows a modular, layered architecture
with separation of concerns.

```text
HTTP Client
    |
    v
API Router
    |
    v
Schemas / Dependencies
    |
    v
Service Layer
    |
    v
Repository Layer
    |
    v
SQLAlchemy ORM
    |
    v
MySQL Database
```

### Architecture Responsibilities

- **API:** HTTP endpoints and request handling.
- **Schemas:** Input validation and response serialization.
- **Services:** Business logic and transaction management.
- **Repositories:** Database queries and persistence.
- **Models:** Database entity definitions.
- **Core:** Application configuration and security.
- **Migrations:** Database schema versioning.

## Project Structure

Target project structure:

```text
fastapi-products-api/
|
|-- app/
|   |-- main.py
|   |-- core/
|   |   |-- config.py
|   |   `-- security.py
|   |-- db/
|   |   `-- database.py
|   |-- models/
|   |   |-- user.py
|   |   `-- product.py
|   |-- schemas/
|   |   |-- user.py
|   |   |-- auth.py
|   |   `-- product.py
|   |-- repositories/
|   |   |-- user_repository.py
|   |   `-- product_repository.py
|   |-- services/
|   |   |-- auth_service.py
|   |   `-- product_service.py
|   `-- api/
|       |-- dependencies.py
|       `-- v1/
|           |-- router.py
|           |-- auth.py
|           `-- products.py
|
|-- migrations/
|   |-- versions/
|   `-- env.py
|-- tests/
|-- .env.example
|-- .gitignore
|-- alembic.ini
|-- requirements.txt
`-- README.md
```

## Requirements

- Python 3.12+
- MySQL Server
- Git
- pip

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd fastapi-products-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a template.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Configure the database credentials and generate
a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Never commit the `.env` file to version control.

### 5. Create the database

```sql
CREATE DATABASE fastapi_products
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 6. Run database migrations

```bash
alembic upgrade head
```

Check the current migration:

```bash
alembic current
```

### 7. Start the application

```bash
python -m uvicorn app.main:app --reload --port 8011
```

The application will be available at:

http://localhost:8011

## API Documentation

FastAPI automatically generates OpenAPI documentation.

| Resource | URL |
|----------|-----|
| API | http://localhost:8011 |
| Swagger UI | http://localhost:8011/docs |
| ReDoc | http://localhost:8011/redoc |
| OpenAPI JSON | http://localhost:8011/openapi.json |

## API Endpoints

### System

| Method | Endpoint | Status |
|--------|----------|--------|
| GET | / | Implemented |
| GET | /health | Implemented |

### Authentication

| Method | Endpoint | Status |
|--------|----------|--------|
| POST | /api/v1/auth/register | Planned |
| POST | /api/v1/auth/login | Planned |
| GET | /api/v1/auth/me | Planned |

### Products

| Method | Endpoint | Status |
|--------|----------|--------|
| GET | /api/v1/products | Planned |
| GET | /api/v1/products/{id} | Planned |
| POST | /api/v1/products | Planned |
| PATCH | /api/v1/products/{id} | Planned |
| DELETE | /api/v1/products/{id} | Planned |

## Authentication

The planned authentication mechanism uses JWT
access tokens and Argon2 password hashing.

Protected endpoints will require the following header:

```http
Authorization: Bearer <access_token>
```

Security foundations currently include:

- Argon2 password hashing.
- Password verification.
- JWT access token generation.
- Environment-based secret configuration.
- User database model and validation schemas.

## Database Migrations

Generate a new migration:

```bash
alembic revision --autogenerate -m "migration description"
```

Review the generated migration before applying it.

Apply pending migrations:

```bash
alembic upgrade head
```

View migration history:

```bash
alembic history
```

## Development Roadmap

- [x] Python virtual environment
- [x] FastAPI initialization
- [x] Swagger and OpenAPI documentation
- [x] Modular project architecture
- [x] Environment configuration
- [x] MySQL connection
- [x] SQLAlchemy integration
- [x] Alembic configuration
- [x] User database model
- [x] User validation schemas
- [x] Initial database migration
- [x] Password hashing with Argon2
- [x] JWT token generation
- [x] User repository
- [ ] Authentication service
- [ ] User registration endpoint
- [ ] Login endpoint
- [ ] JWT validation dependencies
- [ ] Protected endpoints
- [ ] Product database model
- [ ] Product CRUD operations
- [ ] Pagination and filtering
- [ ] Centralized exception handling
- [ ] Automated testing with Pytest
- [ ] Docker and Docker Compose
- [ ] CI/CD with GitHub Actions
- [ ] Production deployment

## Security Considerations

- Passwords must never be stored in plain text.
- Secrets must be managed through environment variables.
- Database credentials must not be committed.
- JWT tokens must have an expiration time.
- Production environments must use HTTPS.
- Authorization and rate limiting must be implemented
  before production deployment.

## Project Status

Currently under active development.

The project is intended for educational and portfolio
purposes and is not yet production-ready.
