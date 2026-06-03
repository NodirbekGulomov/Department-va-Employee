from fastapi import FastAPI

from app.apis.department_api import router as department_router
from app.apis.employee_api import router as employee_router

app = FastAPI()
app.include_router(department_router)
app.include_router(employee_router)
