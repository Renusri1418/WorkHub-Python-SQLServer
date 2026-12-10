
from dao.employee_service import IEmployeeService
from entity.employee import Employee
from exception.custom_exceptions import (
    EmployeeNotFoundError,
    CircularReportingError
)


class EmployeeService(IEmployeeService):

    def __init__(self):
        # Temporary in-memory storage
        self._employees = {}

    def get_employee_by_id(self, employee_id):
        employee = self._employees.get(employee_id)

        if employee is None:
            raise EmployeeNotFoundError(
                f"Employee with ID {employee_id} not found."
            )

        return employee

    def get_all_employees(self):
        return list(self._employees.values())

    def add_employee(self, employee_data):
        if not isinstance(employee_data, Employee):
            raise TypeError("employee_data must be an Employee object.")

        employee_id = employee_data.get_employee_id()

        if employee_id is None:
            raise ValueError("Employee ID is required.")

        if employee_id in self._employees:
            raise ValueError("Employee ID already exists.")

        self._employees[employee_id] = employee_data
        return employee_data

    def update_employee(self, employee_data):
        if not isinstance(employee_data, Employee):
            raise TypeError("employee_data must be an Employee object.")

        employee_id = employee_data.get_employee_id()

        if employee_id not in self._employees:
            raise EmployeeNotFoundError(
                f"Employee with ID {employee_id} not found."
            )

        self._employees[employee_id] = employee_data
        return employee_data

    def delete_employee(self, employee_id):
        employee = self.get_employee_by_id(employee_id)
        del self._employees[employee_id]
        return employee

    def assign_manager(self, employee_id, manager_id):
        employee = self.get_employee_by_id(employee_id)
        manager = self.get_employee_by_id(manager_id)

        if employee is manager:
            raise CircularReportingError(
                "An employee cannot be their own manager."
            )

        # Check whether the assignment creates a reporting cycle.
        current = manager

        while current is not None:
            if current is employee:
                raise CircularReportingError(
                    "Manager assignment would create a reporting cycle."
                )

            current = current.get_manager()

        employee.set_manager(manager)

        if hasattr(manager, "add_direct_report"):
            manager.add_direct_report(employee)

        return employee
