# Week 5 - Project 3
# Pydantic data validation

from pydantic import ValidationError

from askgov.models import Employee, ServiceTicket, StudentRecord


def main() -> None:

    print("=== Valid Employee ===")

    employee = Employee(
        employee_id="EMP001",
        name="Jordan",
        department="IT",
        office_location="Building A"
    )

    print(employee.model_dump_json(indent=2))

    print("\n=== Valid Service Ticket ===")

    ticket = ServiceTicket(
        ticket_id="INC0000001",
        employee_id="EMP001",
        short_description="Unable to access employee portal",
        priority=2
    )

    print(ticket.model_dump_json(indent=2))

    print("\n=== Valid Student Record ===")

    student = StudentRecord(
        name="Alex",
        score=97
    )

    print(student.model_dump())

    print("\n=== Invalid Ticket Priority ===")

    try:
        ServiceTicket(
            ticket_id="INC0000002",
            employee_id="EMP001",
            short_description="Password reset request",
            priority=9
        )

    except ValidationError as error:
        print("Validation failed:")
        print(error)


if __name__ == "__main__":
    main()
