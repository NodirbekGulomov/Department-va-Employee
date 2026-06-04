from pydantic import BaseModel

from app.schemas.employee_schemas import EmployeeResponse


class DepartmentCreate(BaseModel):
    name: str


class DepartmentUpdate(BaseModel):
    name: str


class DepartmentResponse(BaseModel):
    id: int
    name: str
    employees: list[EmployeeResponse] = []

    model_config = {"from_attributes": True}
