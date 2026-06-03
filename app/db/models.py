from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="department", cascade="all, delete-orphan"
    )


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str]
    position: Mapped[str]
    salary = Mapped[Numeric] = mapped_column(Numeric(precision=11, scale=2))
    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id"), unique=True
    )

    department: Mapped["Department"] = relationship(back_populates="employees")
