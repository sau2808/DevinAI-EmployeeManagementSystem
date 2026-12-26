from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class EmployeeRequest(BaseModel):
    # POST and PUT both require a complete set of editable fields.
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    employee_name: str = Field(min_length=1)
    email: EmailStr
    department: str = Field(min_length=1)
    designation: str = Field(min_length=1)
    salary: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    location: str = Field(min_length=1)

    @field_validator("email")
    @classmethod
    def normalize_email(cls, email: str) -> str:
        # Store one spelling so the unique constraint also catches case variants.
        return email.lower()


class EmployeeResponse(EmployeeRequest):
    # Read fields directly from the SQLAlchemy object, including its generated ID.
    model_config = ConfigDict(from_attributes=True)

    employee_id: int
