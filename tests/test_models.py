"""Automated tests for AskGov data models."""
import pytest
from pydantic import ValidationError

from askgov.models import Employee, ServiceTicket, StudentRecord


def test_valid_employee():
    employee = Employee(
        employee_id="EMP001",
        name="Jordan",
        department="IT",
        role="employee",
        office_location="Building A",
    )

    assert employee.employee_id == "EMP001"
    assert employee.name == "Jordan"
    assert employee.active is True


def test_valid_service_ticket():
    ticket = ServiceTicket(
        ticket_id="INC0000001",
        employee_id="EMP001",
        short_description="Unable to access employee portal",
        priority=2,
    )

    assert ticket.priority == 2
    assert ticket.status == "new"
    assert ticket.assigned_to is None


def test_valid_student_record():
    student = StudentRecord(
        name="Alex",
        score=97,
    )

    assert student.name == "Alex"
    assert student.score == 97


@pytest.mark.parametrize("priority", [0, 9, "2"])
def test_invalid_ticket_priority(priority):
    with pytest.raises(ValidationError):
        ServiceTicket(
            ticket_id="INC0000002",
            employee_id="EMP001",
            short_description="Password reset request",
            priority=priority,
        )


@pytest.mark.parametrize("score", [-1, 101, 150])
def test_invalid_student_score(score):
    with pytest.raises(ValidationError):
        StudentRecord(
            name="Chris",
            score=score,
        )
