from typing import Annotated

from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session

from config.database import get_db
from schemas.employee_schema import EmployeeRequest, EmployeeResponse
from services import employee_service

router = APIRouter(prefix="/api/employees", tags=["Employees"])

# Reuse the same session dependency and ID validation across routes.
Database = Annotated[Session, Depends(get_db)]
EmployeeId = Annotated[int, Path(gt=0, le=2**63 - 1)]


@router.post("", response_model=EmployeeResponse, status_code=201)
def create_employee(data: EmployeeRequest, db: Database):
    return employee_service.create_employee(db, data)


@router.get("", response_model=list[EmployeeResponse])
def list_employees(db: Database):
    return employee_service.list_employees(db)


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: EmployeeId, db: Database):
    return employee_service.get_employee(db, employee_id)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: EmployeeId, data: EmployeeRequest, db: Database):
    return employee_service.update_employee(db, employee_id, data)


@router.delete("/{employee_id}", status_code=204)
def delete_employee(employee_id: EmployeeId, db: Database):
    employee_service.delete_employee(db, employee_id)
