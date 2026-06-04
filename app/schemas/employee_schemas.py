from decimal import Decimal

from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    full_name: str
    position: str
    salary: Decimal
    department_id: int


class EmployeeUpdate(BaseModel):
    full_name: str | None = None
    position: str | None = None
    salary: Decimal | None = None
    department_id: int | None = None


class EmployeeResponse(BaseModel):
    id: int
    full_name: str
    position: str
    salary: Decimal
    department_id: int

    model_config = {"from_attributes": True}
