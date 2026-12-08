
import unittest
from datetime import date

from entity.employee import Employee
from entity.manager import Manager
from entity.department import Department
from entity.leave_request import LeaveRequest
from entity.timesheet import Timesheet
from entity.performance_review import PerformanceReview
from entity.payroll_record import PayrollRecord


class TestWorkHubEntities(unittest.TestCase):

    def setUp(self):
        self.manager = Manager(
            101, "Ravi", "Kumar",
            "ravi@workhub.com", None, 75000
        )

        self.employee = Employee(
            102, "Priya", "Sharma",
            "priya@workhub.com", None, 45000
        )

    def test_employee_creation(self):
        self.assertEqual(
            self.employee.get_first_name(), "Priya"
        )

    def test_negative_salary_rejected(self):
        with self.assertRaises(ValueError):
            self.employee.set_salary(-5000)

    def test_manager_inheritance(self):
        self.assertIsInstance(self.manager, Employee)

    def test_manager_direct_report(self):
        self.manager.add_direct_report(self.employee)
        self.assertEqual(
            len(self.manager.get_direct_reports()), 1
        )

    def test_department_headcount(self):
        department = Department(1, "HR", 1)
        department.add_employee(self.employee)
        self.assertEqual(department.headcount(), 1)

    def test_leave_calculate_days(self):
        leave = LeaveRequest(
            1, self.employee, "Casual",
            date(2026, 12, 10),
            date(2026, 12, 12)
        )
        self.assertEqual(leave.calculate_days(), 3)

    def test_invalid_leave_dates(self):
        with self.assertRaises(ValueError):
            LeaveRequest(
                2, self.employee, "Casual",
                date(2026, 12, 15),
                date(2026, 12, 10)
            )

    def test_timesheet_valid_hours(self):
        sheet = Timesheet(
            1, self.employee, date(2026, 12, 8), 8, 2
        )
        self.assertTrue(sheet.validate_hours())

    def test_timesheet_invalid_hours(self):
        with self.assertRaises(ValueError):
            Timesheet(
                2, self.employee, date(2026, 12, 8), 25, 0
            )

    def test_review_valid_rating(self):
        review = PerformanceReview(
            1, self.employee, self.manager, 5, "Excellent"
        )
        self.assertTrue(review.submit())

    def test_review_invalid_rating(self):
        with self.assertRaises(ValueError):
            PerformanceReview(
                2, self.employee, self.manager, 6, "Invalid"
            )

    def test_payroll_calculation(self):
        payroll = PayrollRecord(
            1, self.employee, 50000, 5000
        )
        self.assertEqual(payroll.net_pay, 45000)


if __name__ == "__main__":
    unittest.main()
