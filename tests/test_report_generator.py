
import unittest
from datetime import date, timedelta

from main.report_generator import ReportGenerator


class ManagerStub:
    def __init__(self, direct_reports):
        self.direct_reports = direct_reports

    def get_direct_reports(self):
        return self.direct_reports


class TestReportGenerator(unittest.TestCase):

    def test_empty_collections(self):
        self.assertEqual(ReportGenerator.get_departments_by_headcount([]), [])
        self.assertEqual(ReportGenerator.get_employees_on_leave_today([]), [])
        self.assertEqual(ReportGenerator.get_average_overtime_by_department([], {}), {})
        self.assertEqual(ReportGenerator.get_top_rated_employees([], 5), [])
        self.assertEqual(ReportGenerator.get_pending_leave_approvals([], None), [])
        self.assertEqual(ReportGenerator.get_salary_distribution_by_department([]), {})

    def test_departments_by_headcount(self):
        employees = [
            {"department": "IT"},
            {"department": "IT"},
            {"department": "HR"}
        ]
        result = ReportGenerator.get_departments_by_headcount(employees)
        self.assertEqual(result[0], {"department": "IT", "headcount": 2})

    def test_employees_on_leave_today(self):
        today = date.today()
        requests = [
            {
                "status": "Approved",
                "start_date": today - timedelta(days=1),
                "end_date": today + timedelta(days=1)
            },
            {
                "status": "Pending",
                "start_date": today,
                "end_date": today
            }
        ]
        result = ReportGenerator.get_employees_on_leave_today(requests)
        self.assertEqual(len(result), 1)

    def test_average_overtime_by_department(self):
        timesheets = [
            {"employee": {"employee_id": 1}, "overtime_hours": 2},
            {"employee": {"employee_id": 2}, "overtime_hours": 4}
        ]
        result = ReportGenerator.get_average_overtime_by_department(
            timesheets, {1: "IT", 2: "IT"}
        )
        self.assertEqual(result["IT"], 3.0)

    def test_top_rated_employees(self):
        reviews = [
            {"employee": "Employee A", "rating": 4},
            {"employee": "Employee A", "rating": 5},
            {"employee": "Employee B", "rating": 3}
        ]
        result = ReportGenerator.get_top_rated_employees(reviews, 1)
        self.assertEqual(result[0]["employee"], "Employee A")
        self.assertEqual(result[0]["average_rating"], 4.5)

    def test_pending_leave_approvals(self):
        manager = ManagerStub(["Employee A"])
        requests = [
            {"status": "Pending", "employee": "Employee A"},
            {"status": "Pending", "employee": "Employee B"},
            {"status": "Approved", "employee": "Employee A"}
        ]
        result = ReportGenerator.get_pending_leave_approvals(
            requests, manager
        )
        self.assertEqual(len(result), 1)

    def test_salary_distribution_by_department(self):
        employees = [
            {"department": "IT", "salary": 30000},
            {"department": "IT", "salary": 50000},
            {"department": "HR", "salary": 40000}
        ]
        result = ReportGenerator.get_salary_distribution_by_department(employees)
        self.assertEqual(result["IT"]["minimum"], 30000)
        self.assertEqual(result["IT"]["maximum"], 50000)
        self.assertEqual(result["IT"]["average"], 40000)


if __name__ == "__main__":
    unittest.main()
