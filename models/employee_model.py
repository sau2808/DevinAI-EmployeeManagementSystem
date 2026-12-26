from decimal import Decimal

from sqlalchemy import Numeric
from sqlalchemy.orm import Mapped, mapped_column

from config.database import Base


class Employee(Base):
    __tablename__ = "employees"

    # SQLite assigns the ID and enforces uniqueness even for simultaneous requests.
    employee_id: Mapped[int] = mapped_column(primary_key=True)
    employee_name: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    department: Mapped[str]
    designation: Mapped[str]
    salary: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    location: Mapped[str]
