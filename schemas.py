from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from models import EmploymentStatus


# ─── Department ─────────────────────────────────────────────────────────────

class DepartmentCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None


class Department(DepartmentCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Salary History ──────────────────────────────────────────────────────────

class SalaryRecordCreate(BaseModel):
    old_salary: float = Field(..., gt=0)
    new_salary: float = Field(..., gt=0)
    reason: Optional[str] = None


class SalaryRecord(SalaryRecordCreate):
    id: int
    employee_id: int
    changed_at: datetime

    class Config:
        from_attributes = True


# ─── Employee ────────────────────────────────────────────────────────────────

class EmployeeCreate(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)
    email: EmailStr
    phone: Optional[str] = None
    role: str = Field(..., min_length=1, max_length=100)
    salary: float = Field(..., gt=0)
    department_id: int
    status: Optional[EmploymentStatus] = EmploymentStatus.active


class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None
    salary: Optional[float] = Field(None, gt=0)
    department_id: Optional[int] = None
    status: Optional[EmploymentStatus] = None


class Employee(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    phone: Optional[str]
    role: str
    status: EmploymentStatus
    salary: float
    department_id: int
    department: Optional[Department]
    hire_date: datetime
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
