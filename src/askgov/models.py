"""AskGov data validation models."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class AskGovModel(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        str_strip_whitespace=True,
        validate_assignment=True
    )


class Employee(AskGovModel):

    employee_id: str = Field(pattern=r"^EMP\d{3}$")
    name: str = Field(min_length=1)
    department: str = Field(min_length=1)

    role: Literal[
        "employee",
        "hr_admin",
        "supervisor"
    ] = "employee"

    office_location: str | None = None
    active: bool = True


class ServiceTicket(AskGovModel):

    ticket_id: str = Field(pattern=r"^INC\d{7}$")
    employee_id: str = Field(pattern=r"^EMP\d{3}$")
    short_description: str = Field(min_length=1)

    priority: int = Field(ge=1, le=5)

    status: Literal[
        "new",
        "in_progress",
        "resolved",
        "closed"
    ] = "new"

    assigned_to: str | None = None


class StudentRecord(AskGovModel):

    name: str = Field(min_length=1)
    score: int = Field(ge=0, le=100)
