from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db_dependency import get_db
from app.schemas.department_schemas import (
    DepartmentCreate,
    DepartmentResponse,
    DepartmentUpdate,
)
from app.services import department_service

router = APIRouter(tags=["Departments"])


@router.post("/departments", response_model=DepartmentResponse)
def create_department(data: DepartmentCreate, db: Session = Depends(get_db)):
    return department_service.create(db, data)


@router.get("/departments", response_model=list[DepartmentResponse])
def get_all_departments(db: Session = Depends(get_db)):
    return department_service.get_all(db)


@router.get("/departments/{id}", response_model=DepartmentResponse)
def get_department(department_id: int, db: Session = Depends(get_db)):
    return department_service.get(db, department_id)


@router.put("/departments/{id}", response_model=DepartmentResponse)
def update_department(
    department_id: int, data: DepartmentUpdate, db: Session = Depends(get_db)
):
    return department_service.update(db, department_id, data)


@router.delete("/departments/{id}", status_code=204)
def delete_department(department_id: int, db: Session = Depends(get_db)):
    return department_service.delete(db, department_id)
