# Employee Management REST API

A production-ready REST API built with **FastAPI**, **SQLAlchemy**, and **SQLite** demonstrating core backend fundamentals.

## Tech Stack
- **FastAPI** — high-performance async web framework
- **SQLAlchemy** — ORM with relationship mapping
- **SQLite** — lightweight SQL database (swap for PostgreSQL in prod)
- **Pydantic v2** — data validation and serialization

## Features
- Full CRUD for Employees and Departments
- Filter employees by department or role
- Automatic salary history tracking on updates
- Analytics endpoints (headcount, avg salary per dept)
- Auto-generated Swagger docs at `/docs`

## Setup

```bash
pip install -r requirements.txt
python main.py
```

Visit `http://localhost:8000/docs` for interactive API docs.

## API Overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/departments/` | Create department |
| GET | `/departments/` | List departments |
| GET | `/departments/{id}` | Get department |
| PUT | `/departments/{id}` | Update department |
| DELETE | `/departments/{id}` | Delete department |
| POST | `/employees/` | Create employee |
| GET | `/employees/` | List employees (filter by dept/role) |
| GET | `/employees/{id}` | Get employee |
| PUT | `/employees/{id}` | Update employee |
| DELETE | `/employees/{id}` | Delete employee |
| GET | `/employees/{id}/salary-history` | Salary history |
| POST | `/employees/{id}/salary` | Add salary record |
| GET | `/analytics/headcount` | Headcount by dept |
| GET | `/analytics/avg-salary` | Avg salary by dept |

## Project Structure
```
employee-management-api/
├── main.py        # FastAPI app, route definitions
├── database.py    # DB engine and session
├── models.py      # SQLAlchemy ORM models
├── schemas.py     # Pydantic request/response schemas
├── crud.py        # Database operations
└── requirements.txt
```
