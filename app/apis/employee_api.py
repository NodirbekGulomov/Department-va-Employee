from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db_dependency import get_db
from app.schemas import employee_schemas
from app.schemas.employee_schemas import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
)
from app.services import employee_service

router = APIRouter(tags=["Employees"])


@router.post("/employee", response_model=EmployeeResponse)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    return employee_service.create(db, data)


@router.get("/employees", response_model=list[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):
    return employee_service.get_all(db)


@router.get("/employees/{id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    return employee_service.get(db, employee_id)


@router.patch("/employees/{id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int, data: EmployeeUpdate, db: Session = Depends(get_db)
):
    return employee_service.update(db, employee_id, data)


@router.delete("/employees/{id}", status_code=204)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    return employee_service.delete(db, employee_id)
