from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db_dependency import get_db
from app.schemas import employee_schemas
from app.schemas.employee_schemas import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
)

router = APIRouter()


@router.post("/employee", response_model=EmployeeResponse)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    return employee_schemas.create(db, data)


@router.get("/employees", response_model=list[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):
    return employee_schemas.get_all(db)


@router.get("/employees/{id}", response_model=EmployeeResponse)
def get_department(employee_id: int, db: Session = Depends(get_db)):
    return employee_schemas.get(db, employee_id)


@router.put("/employees/{id}", response_model=EmployeeResponse)
def update_department(
    employee_id: int, data: EmployeeUpdate, db: Session = Depends(get_db)
):
    return employee_schemas.update(db, employee_id, data)


@router.delete("/employees/{id}", status_code=204)
def delete(employee_id: int, db: Session = Depends(get_db)):
    return employee_schemas.delete(db, employee_id)
