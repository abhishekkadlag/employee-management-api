from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional

import models
import schemas


# ─── Department CRUD ─────────────────────────────────────────────────────────

def get_department(db: Session, dept_id: int):
    return db.query(models.Department).filter(models.Department.id == dept_id).first()


def get_department_by_name(db: Session, name: str):
    return db.query(models.Department).filter(models.Department.name == name).first()


def get_departments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Department).offset(skip).limit(limit).all()


def create_department(db: Session, dept: schemas.DepartmentCreate):
    obj = models.Department(**dept.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_department(db: Session, dept_id: int, dept: schemas.DepartmentCreate):
    obj = get_department(db, dept_id)
    if not obj:
        return None
    for key, value in dept.model_dump(exclude_unset=True).items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete_department(db: Session, dept_id: int):
    obj = get_department(db, dept_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True


# ─── Employee CRUD ───────────────────────────────────────────────────────────

def get_employee(db: Session, emp_id: int):
    return db.query(models.Employee).filter(models.Employee.id == emp_id).first()


def get_employee_by_email(db: Session, email: str):
    return db.query(models.Employee).filter(models.Employee.email == email).first()


def get_employees(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    department_id: Optional[int] = None,
    role: Optional[str] = None,
):
    q = db.query(models.Employee)
    if department_id:
        q = q.filter(models.Employee.department_id == department_id)
    if role:
        q = q.filter(models.Employee.role.ilike(f"%{role}%"))
    return q.offset(skip).limit(limit).all()


def create_employee(db: Session, employee: schemas.EmployeeCreate):
    obj = models.Employee(**employee.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_employee(db: Session, emp_id: int, employee: schemas.EmployeeUpdate):
    obj = get_employee(db, emp_id)
    if not obj:
        return None
    updates = employee.model_dump(exclude_unset=True)
    if "salary" in updates and updates["salary"] != obj.salary:
        record = models.SalaryHistory(
            employee_id=emp_id,
            old_salary=obj.salary,
            new_salary=updates["salary"],
            reason="Updated via API",
        )
        db.add(record)
    for key, value in updates.items():
        setattr(obj, key, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete_employee(db: Session, emp_id: int):
    obj = get_employee(db, emp_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True


# ─── Salary History ──────────────────────────────────────────────────────────

def get_salary_history(db: Session, emp_id: int):
    return (
        db.query(models.SalaryHistory)
        .filter(models.SalaryHistory.employee_id == emp_id)
        .order_by(models.SalaryHistory.changed_at.desc())
        .all()
    )


def add_salary_record(db: Session, emp_id: int, record: schemas.SalaryRecordCreate):
    obj = models.SalaryHistory(employee_id=emp_id, **record.model_dump())
    db.add(obj)
    # also update current salary on employee
    emp = get_employee(db, emp_id)
    emp.salary = record.new_salary
    db.commit()
    db.refresh(obj)
    return obj


# ─── Analytics ───────────────────────────────────────────────────────────────

def headcount_by_department(db: Session):
    rows = (
        db.query(models.Department.name, func.count(models.Employee.id).label("headcount"))
        .outerjoin(models.Employee)
        .group_by(models.Department.id)
        .all()
    )
    return [{"department": r.name, "headcount": r.headcount} for r in rows]


def avg_salary_by_department(db: Session):
    rows = (
        db.query(models.Department.name, func.avg(models.Employee.salary).label("avg_salary"))
        .join(models.Employee)
        .group_by(models.Department.id)
        .all()
    )
    return [{"department": r.name, "avg_salary": round(r.avg_salary or 0, 2)} for r in rows]
