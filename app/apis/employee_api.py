from fastapi import APIRouter

from app.schemas import employee_schemas
from app.schemas.employee_schemas import (
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
)

router = APIRouter()


@router.post("/employee", response_model=EmployeeResponse)
def create_employee(data: EmployeeCreate):
    return employee_schemas.create(data)


@router.get("/employees", response_model=list[EmployeeResponse])
def get_all_employees():
    return employee_schemas.get_all()


@router.get("/employees/{id}", response_model=EmployeeResponse)
def get_department(employee_id: int):
    return employee_schemas.get(employee_id)


@router.put("/employees/{id}", response_model=EmployeeResponse)
def update_department(employee_id: int, data: EmployeeUpdate):
    return employee_schemas.update(employee_id, data)


@router.delete("/employees/{id}", status_code=204)
def delete(employee_id: int):
    return employee_schemas.delete(employee_id)
