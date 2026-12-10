
import unittest

from dao.employee_service_impl import EmployeeService
from entity.employee import Employee
from exception.custom_exceptions import (
    EmployeeNotFoundError,
    CircularReportingError
)


class TestEmployeeService(unittest.TestCase):

    def setUp(self):
        self.service = EmployeeService()

        self.employee1 = Employee(
            employee_id=1,
            first_name="Arun",
            last_name="Kumar",
            salary=30000
        )

        self.employee2 = Employee(
            employee_id=2,
            first_name="Priya",
            last_name="Sharma",
            salary=40000
        )

        self.employee3 = Employee(
            employee_id=3,
            first_name="Rahul",
            last_name="Ravi",
            salary=50000
        )

        self.service.add_employee(self.employee1)
        self.service.add_employee(self.employee2)
        self.service.add_employee(self.employee3)

    def test_get_employee(self):
        result = self.service.get_employee_by_id(1)
        self.assertEqual(result.get_full_name(), "Arun Kumar")

    def test_get_all_employees(self):
        self.assertEqual(len(self.service.get_all_employees()), 3)

    def test_update_employee(self):
        updated = Employee(1, "Arun", "Kumar", salary=60000)
        self.service.update_employee(updated)
        self.assertEqual(
            self.service.get_employee_by_id(1).get_salary(), 60000
        )

    def test_delete_employee(self):
        self.service.delete_employee(1)
        self.assertEqual(len(self.service.get_all_employees()), 2)

    def test_employee_not_found(self):
        with self.assertRaises(EmployeeNotFoundError):
            self.service.get_employee_by_id(99)

    def test_assign_manager(self):
        self.service.assign_manager(1, 2)
        self.assertIs(self.employee1.get_manager(), self.employee2)

    def test_circular_reporting(self):
        self.service.assign_manager(1, 2)
        self.service.assign_manager(2, 3)

        with self.assertRaises(CircularReportingError):
            self.service.assign_manager(3, 1)


if __name__ == "__main__":
    unittest.main()
