
class Department:

    def __init__(
        self,
        department_id=None,
        department_name=None,
        plant_id=None,
        employees=None
    ):
        self.__department_id = department_id
        self.__department_name = department_name
        self.__plant_id = plant_id
        self.__employees = employees if employees is not None else []

    @property
    def department_id(self):
        return self.__department_id

    @property
    def department_name(self):
        return self.__department_name

    @department_name.setter
    def department_name(self, value):
        if not value or not value.strip():
            raise ValueError("Department name cannot be empty.")
        self.__department_name = value

    @property
    def plant_id(self):
        return self.__plant_id

    @property
    def employees(self):
        return self.__employees.copy()

    def add_employee(self, employee):
        if employee not in self.__employees:
            self.__employees.append(employee)

    def headcount(self):
        return len(self.__employees)
