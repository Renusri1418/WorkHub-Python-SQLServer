
import unittest
from datetime import date

from entity.person import Person
from entity.employee import Employee
from entity.manager import Manager
from entity.department import Department
from entity.leave_request import LeaveRequest
from entity.performance_review import PerformanceReview


class TestOOPConcepts(unittest.TestCase):

    def setUp(self):
        self.manager = Manager(
            101, "Ravi", "Kumar",
            "ravi@workhub.com", None, 75000
        )
        self.employee = Employee(
            102, "Priya", "Sharma",
            "priya@workhub.com", None, 45000
        )

    def test_abstraction(self):
        with self.assertRaises(TypeError):
            Person()

    def test_inheritance(self):
        self.assertIsInstance(self.employee, Person)
        self.assertIsInstance(self.manager, Employee)

    def test_polymorphism(self):
        people = [self.employee, self.manager]
        names = [person.get_full_name() for person in people]
        self.assertEqual(names, ["Priya Sharma", "Ravi Kumar"])

    def test_composition(self):
        department = Department(1, "HR", 1)
        department.add_employee(self.employee)
        self.assertEqual(department.headcount(), 1)

    def test_manager_approval_polymorphism(self):
        leave = LeaveRequest(
            1, self.employee, "Casual",
            date(2026, 12, 10), date(2026, 12, 12)
        )
        self.manager.approve_leave(leave)
        self.assertEqual(leave.status, "Approved")

    def test_manager_review(self):
        self.manager.add_direct_report(self.employee)
        result = self.manager.conduct_review(self.employee)
        self.assertIs(result, self.employee)


if __name__ == "__main__":
    unittest.main()
