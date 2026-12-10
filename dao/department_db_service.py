
from dao.department_service import IDepartmentService
from util.database_context import DatabaseContext
from exception.custom_exceptions import DepartmentNotFoundError


class DepartmentDBService(IDepartmentService):

    def get_department_by_id(self, department_id):
        query = """
            SELECT DepartmentID, DepartmentName, PlantID
            FROM Department
            WHERE DepartmentID = ?
        """
        rows = DatabaseContext.fetch_all(query, (department_id,))

        if not rows:
            raise DepartmentNotFoundError(
                f"Department with ID {department_id} not found."
            )

        return rows[0]

    def get_all_departments(self):
        query = """
            SELECT DepartmentID, DepartmentName, PlantID
            FROM Department
        """
        return DatabaseContext.fetch_all(query)

    def add_department(self, department_data):
        query = """
            INSERT INTO Department (DepartmentName, PlantID)
            OUTPUT INSERTED.DepartmentID
            VALUES (?, ?)
        """
        result = DatabaseContext.fetch_one(
            query,
            (
                department_data.department_name,
                department_data.plant_id
            )
        )

        return result[0]

    def update_department(self, department_data):
        query = """
            UPDATE Department
            SET DepartmentName = ?, PlantID = ?
            WHERE DepartmentID = ?
        """
        result = DatabaseContext.execute_query(
            query,
            (
                department_data.department_name,
                department_data.plant_id,
                department_data.department_id
            )
        )

        if result == 0:
            raise DepartmentNotFoundError(
                f"Department with ID {department_data.department_id} not found."
            )

        return True

    def delete_department(self, department_id):
        self.get_department_by_id(department_id)

        query = "DELETE FROM Department WHERE DepartmentID = ?"
        DatabaseContext.execute_query(query, (department_id,))

        return True
