
from dao.department_service import IDepartmentService


class DepartmentService(IDepartmentService):

    def __init__(self):
        self._departments = {}

    def get_department_by_id(self, department_id):
        if department_id not in self._departments:
            raise ValueError(f"Department {department_id} not found.")
        return self._departments[department_id]

    def get_all_departments(self):
        return list(self._departments.values())

    def add_department(self, department_data):
        department_id = department_data.department_id

        if department_id is None or department_id in self._departments:
            raise ValueError("Invalid or duplicate department ID.")

        self._departments[department_id] = department_data
        return department_data

    def update_department(self, department_data):
        department_id = department_data.department_id

        if department_id not in self._departments:
            raise ValueError("Department not found.")

        self._departments[department_id] = department_data
        return department_data

    def delete_department(self, department_id):
        department = self.get_department_by_id(department_id)
        del self._departments[department_id]
        return department
