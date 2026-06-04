from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Employee
from app.schemas.employee_schemas import EmployeeCreate, EmployeeUpdate


def create(db: Session, data: EmployeeCreate):
    employee = Employee(**data.model_dump())
    db.add(employee)
    db.commit()
    return employee


def get_all(db: Session):
    stmt = select(Employee)
    return db.execute(stmt).scalars()


def get(db: Session, employee_id: int):
    stmt = select(Employee).where(Employee.id == employee_id)
    return db.execute(stmt).scalar_one_or_none()


def update(db: Session, employee_id: int, data: EmployeeUpdate):
    stmt = select(Employee).where(Employee.id == employee_id)
    employee = db.execute(stmt).scalar_one_or_none()

    if employee is None:
        raise HTTPException(
            status_code=404, detail=f"Employee with id[{employee_id}] is not found!"
        )

    if data.full_name:
        employee.full_name = data.full_name

    if data.position:
        employee.position = data.position
    
    if data.salary:
        employee.salary = data.salary

    if data.full_name:
        employee.department_id = data.department_id

    db.commit()
    
    return employee


def delete(db: Session, employee_id: int):
    stmt = select(Employee).where(Employee.id == employee_id)
    employee = db.execute(stmt).scalar_one_or_none()

    if employee is None:
        raise HTTPException(
            status_code=404, detail=f"Employee with id[{employee_id}] is not found!"
        )

    db.delete(employee)
    db.commit()
