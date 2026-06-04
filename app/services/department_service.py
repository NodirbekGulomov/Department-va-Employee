from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Department
from app.schemas.department_schemas import DepartmentCreate, DepartmentUpdate


def create(db: Session, data: DepartmentCreate):
    department = Department(**data.model_dump())
    db.add(department)
    db.commit()
    return department


def get_all(db: Session):
    stmt = select(Department)
    return db.execute(stmt).scalars()


def get(db: Session, department_id: int):
    stmt = select(Department).where(Department.id == department_id)
    return db.execute(stmt).scalar_one_or_none()


def update(db: Session, department_id: int, data: DepartmentUpdate):
    stmt = select(Department).where(Department.id == department_id)
    department = db.execute(stmt).scalar_one_or_none()

    if department is None:
        raise HTTPException(
            status_code=404, detail=f"Department with id[{department_id}] is not found!"
        )

    if data.name:
        department.name = data.name

    db.commit()
    return department


def delete(db: Session, department_id: int):
    stmt = select(Department).where(Department.id == department_id)
    department = db.execute(stmt).scalar_one_or_none()

    if department is None:
        raise HTTPException(
            status_code=404, detail=f"Department with id[{department_id}] is not found!"
        )

    db.delete(department)
    db.commit()
