
from dao.employee_service import IEmployeeService
from util.database_context import DatabaseContext
from exception.custom_exceptions import (
    EmployeeNotFoundError,
    CircularReportingError
)


class EmployeeDBService(IEmployeeService):

    def get_employee_by_id(self, employee_id):
        query = "SELECT * FROM Employee WHERE EmployeeID = ?"
        rows = DatabaseContext.fetch_all(query, (employee_id,))

        if not rows:
            raise EmployeeNotFoundError(
                f"Employee {employee_id} not found"
            )
        return rows[0]

    def get_all_employees(self):
        return DatabaseContext.fetch_all(
            "SELECT * FROM Employee"
        )

    def add_employee(self, employee):
        query = """
            INSERT INTO Employee
            (FirstName, LastName, Email, DepartmentID,
            ManagerID, HireDate, Salary)
            OUTPUT INSERTED.EmployeeID
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        result = DatabaseContext.fetch_one(
            query,
            (
                employee.get_first_name(),
                employee.get_last_name(),
                employee.get_email(),
                employee.get_department_id(),
                employee.get_manager_id(),
                employee.get_hire_date(),
                employee.get_salary()
            )
        )

        return result[0]


    def update_employee(self, employee):
        query = """
            UPDATE Employee
            SET FirstName=?, LastName=?, Email=?,
                DepartmentID=?, ManagerID=?, HireDate=?, Salary=?
            WHERE EmployeeID=?
        """

        return DatabaseContext.execute_query(
            query,
            (
                employee.get_first_name(),
                employee.get_last_name(),
                employee.get_email(),
                employee.get_department_id(),
                employee.get_manager_id(),
                employee.get_hire_date(),
                employee.get_salary(),
                employee.get_employee_id()
            )
        )

    def delete_employee(self, employee_id):
        self.get_employee_by_id(employee_id)
        query = "DELETE FROM Employee WHERE EmployeeID = ?"
        return DatabaseContext.execute_query(query, (employee_id,))

    def assign_manager(self, employee_id, manager_id):
        if employee_id == manager_id:
            raise CircularReportingError(
                "An employee cannot be their own manager."
            )

        current_manager_id = manager_id
        while current_manager_id is not None:
            if current_manager_id == employee_id:
                raise CircularReportingError(
                    "Circular reporting relationship detected."
                )

            manager = self.get_employee_by_id(current_manager_id)
            current_manager_id = manager.ManagerID

        self.get_employee_by_id(employee_id)

        query = """
            UPDATE Employee
            SET ManagerID = ?
            WHERE EmployeeID = ?
        """

        return DatabaseContext.execute_query(
            query, (manager_id, employee_id)
        )
