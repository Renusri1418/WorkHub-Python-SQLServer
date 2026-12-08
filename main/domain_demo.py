
from datetime import date

from entity.employee import Employee
from entity.manager import Manager
from entity.department import Department
from entity.leave_request import LeaveRequest
from entity.timesheet import Timesheet
from entity.performance_review import PerformanceReview
from entity.payroll_record import PayrollRecord


def run_demo():

    print("\n===== WORKHUB DOMAIN DEMONSTRATION =====")

    # 1. Create Manager and Employee
    manager = Manager(
        101, "Ravi", "Kumar",
        "ravi@workhub.com", None, 75000
    )

    employee = Employee(
        102, "Priya", "Sharma",
        "priya@workhub.com", None, 45000
    )

    manager.add_direct_report(employee)

    print("\n1. Employee and Manager")
    print(manager.get_full_name())
    print(employee.get_full_name())
    print("Direct reports:", len(manager.get_direct_reports()))

    # 2. Polymorphism
    print("\n2. Polymorphism")
    people = [manager, employee]

    for person in people:
        print(person.get_full_name())

    # 3. Department
    department = Department(1, "Human Resources", 1)
    department.add_employee(employee)

    print("\n3. Department")
    print("Department:", department.department_name)
    print("Headcount:", department.headcount())

    # 4. Leave Request
    leave = LeaveRequest(
        1, employee, "Casual Leave",
        date(2026, 12, 10),
        date(2026, 12, 12)
    )

    manager.approve_leave(leave)

    print("\n4. Leave Request")
    print("Leave days:", leave.calculate_days())
    print("Leave status:", leave.status)

    # 5. Timesheet
    timesheet = Timesheet(
        1, employee, date(2026, 12, 8), 8, 2
    )

    print("\n5. Timesheet")
    print("Hours:", timesheet.hours_worked)
    print("Valid:", timesheet.validate_hours())

    # 6. Performance Review
    review = PerformanceReview(
        1, employee, manager, 5, "Excellent performance"
    )

    print("\n6. Performance Review")
    print("Rating:", review.rating)
    print("Submitted:", review.submit())

    # 7. Payroll
    payroll = PayrollRecord(
        1, employee, 50000, 5000
    )

    print("\n7. Payroll")
    print("Gross pay:", payroll.gross_pay)
    print("Deductions:", payroll.deductions)
    print("Net pay:", payroll.calculate_net_pay())

    # 8. Business rule violations
    print("\n8. Business Rule Validation")

    try:
        employee.set_salary(-5000)
    except ValueError as error:
        print("Salary validation:", error)

    try:
        Timesheet(
            2, employee, date(2026, 12, 8), 25, 0
        )
    except ValueError as error:
        print("Timesheet validation:", error)

    try:
        review.rating = 6
    except ValueError as error:
        print("Review validation:", error)


if __name__ == "__main__":
    run_demo()
