from fastapi import FastAPI, HTTPException, Depends, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional
import uvicorn

from database import get_db, engine
import models
import schemas
import crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Management API",
    description="A REST API for managing employees, departments, and roles.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── Department Endpoints ───────────────────────────────────────────────────

@app.post("/departments/", response_model=schemas.Department, status_code=status.HTTP_201_CREATED, tags=["Departments"])
def create_department(dept: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    if crud.get_department_by_name(db, dept.name):
        raise HTTPException(status_code=400, detail="Department already exists")
    return crud.create_department(db, dept)


@app.get("/departments/", response_model=list[schemas.Department], tags=["Departments"])
def list_departments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_departments(db, skip=skip, limit=limit)


@app.get("/departments/{dept_id}", response_model=schemas.Department, tags=["Departments"])
def get_department(dept_id: int, db: Session = Depends(get_db)):
    dept = crud.get_department(db, dept_id)
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    return dept


@app.put("/departments/{dept_id}", response_model=schemas.Department, tags=["Departments"])
def update_department(dept_id: int, dept: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    updated = crud.update_department(db, dept_id, dept)
    if not updated:
        raise HTTPException(status_code=404, detail="Department not found")
    return updated


@app.delete("/departments/{dept_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Departments"])
def delete_department(dept_id: int, db: Session = Depends(get_db)):
    if not crud.delete_department(db, dept_id):
        raise HTTPException(status_code=404, detail="Department not found")


# ─── Employee Endpoints ─────────────────────────────────────────────────────

@app.post("/employees/", response_model=schemas.Employee, status_code=status.HTTP_201_CREATED, tags=["Employees"])
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    if crud.get_employee_by_email(db, employee.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    if not crud.get_department(db, employee.department_id):
        raise HTTPException(status_code=404, detail="Department not found")
    return crud.create_employee(db, employee)


@app.get("/employees/", response_model=list[schemas.Employee], tags=["Employees"])
def list_employees(
    skip: int = 0,
    limit: int = 100,
    department_id: Optional[int] = Query(None),
    role: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    return crud.get_employees(db, skip=skip, limit=limit, department_id=department_id, role=role)


@app.get("/employees/{emp_id}", response_model=schemas.Employee, tags=["Employees"])
def get_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = crud.get_employee(db, emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp


@app.put("/employees/{emp_id}", response_model=schemas.Employee, tags=["Employees"])
def update_employee(emp_id: int, employee: schemas.EmployeeUpdate, db: Session = Depends(get_db)):
    updated = crud.update_employee(db, emp_id, employee)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated


@app.delete("/employees/{emp_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Employees"])
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    if not crud.delete_employee(db, emp_id):
        raise HTTPException(status_code=404, detail="Employee not found")


@app.get("/employees/{emp_id}/salary-history", response_model=list[schemas.SalaryRecord], tags=["Employees"])
def get_salary_history(emp_id: int, db: Session = Depends(get_db)):
    if not crud.get_employee(db, emp_id):
        raise HTTPException(status_code=404, detail="Employee not found")
    return crud.get_salary_history(db, emp_id)


@app.post("/employees/{emp_id}/salary", response_model=schemas.SalaryRecord, tags=["Employees"])
def add_salary_record(emp_id: int, record: schemas.SalaryRecordCreate, db: Session = Depends(get_db)):
    if not crud.get_employee(db, emp_id):
        raise HTTPException(status_code=404, detail="Employee not found")
    return crud.add_salary_record(db, emp_id, record)


# ─── Analytics Endpoints ────────────────────────────────────────────────────

@app.get("/analytics/headcount", tags=["Analytics"])
def headcount_by_department(db: Session = Depends(get_db)):
    return crud.headcount_by_department(db)


@app.get("/analytics/avg-salary", tags=["Analytics"])
def avg_salary_by_department(db: Session = Depends(get_db)):
    return crud.avg_salary_by_department(db)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)