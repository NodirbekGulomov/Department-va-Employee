from fastapi import APIRouter

from app.schemas.department_schemas import (
    DepartmentCreate,
    DepartmentResponse,
    DepartmentUpdate,
)
from app.services import department_service

router = APIRouter()


@router.post("/departments", response_model=DepartmentResponse)
def create_department(data: DepartmentCreate):
    return department_service.create(data)


@router.get("/departments", response_model=list[DepartmentResponse])
def get_all_departments():
    return department_service.get_all()


@router.get("/departments/{id}", response_model=DepartmentResponse)
def get_department(department_id: int):
    return department_service.get(department_id)


@router.put("/departments/{id}", response_model=DepartmentResponse)
def update_department(department_id: int, data: DepartmentUpdate):
    return department_service.update(department_id, data)


@router.delete("/departments/{id}", status_code=204)
def delete(department_id: int):
    return department_service.delete(department_id)
