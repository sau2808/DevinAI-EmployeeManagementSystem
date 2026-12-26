from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models.employee_model import Employee
from schemas.employee_schema import EmployeeRequest


def save_employee(db: Session, employee: Employee) -> Employee:
    # Both create and update can conflict with an existing email.
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        if "UNIQUE constraint failed: employees.email" in str(error.orig):
            raise HTTPException(status_code=409, detail="Email already registered") from error
        raise

    db.refresh(employee)
    return employee


def create_employee(db: Session, data: EmployeeRequest) -> Employee:
    employee = Employee(**data.model_dump())
    db.add(employee)
    return save_employee(db, employee)


def list_employees(db: Session):
    return db.scalars(select(Employee).order_by(Employee.employee_id)).all()


def get_employee(db: Session, employee_id: int) -> Employee:
    employee = db.get(Employee, employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


def update_employee(db: Session, employee_id: int, data: EmployeeRequest) -> Employee:
    employee = get_employee(db, employee_id)
    # The request schema excludes the primary key, so it cannot be overwritten.
    for field, value in data.model_dump().items():
        setattr(employee, field, value)
    return save_employee(db, employee)


def delete_employee(db: Session, employee_id: int) -> None:
    employee = get_employee(db, employee_id)
    db.delete(employee)
    db.commit()
