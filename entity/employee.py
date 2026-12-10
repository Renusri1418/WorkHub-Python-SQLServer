
from entity.person import Person


class Employee(Person):

    def __init__(
        self,
        employee_id=None,
        first_name=None,
        last_name=None,
        email=None,
        manager=None,
        salary=0,
        department_id=None,
        hire_date=None
    ):
        self.__employee_id = employee_id
        self.__first_name = first_name
        self.__last_name = last_name
        self.__email = email
        self.__manager = None
        self.__salary = 0
        self.__department_id = department_id
        self.__hire_date = hire_date

        if manager is not None:
            self.set_manager(manager)

        self.set_salary(salary)

    def get_employee_id(self):
        return self.__employee_id

    def get_first_name(self):
        return self.__first_name

    def set_first_name(self, first_name):
        self.__first_name = first_name

    def get_full_name(self):
        return f"{self.get_first_name()} {self.get_last_name()}"

    def get_last_name(self):
        return self.__last_name

    def set_last_name(self, last_name):
        self.__last_name = last_name

    def get_email(self):
        return self.__email

    def set_email(self, email):
        self.__email = email

    def get_manager(self):
        return self.__manager

    def set_manager(self, manager):
        if manager is self:
            raise ValueError("An employee cannot be their own manager.")
        self.__manager = manager

    def get_manager_id(self):
        if self.__manager is None:
            return None
        return self.__manager.get_employee_id()

    def get_department_id(self):
        return self.__department_id

    def set_department_id(self, department_id):
        self.__department_id = department_id

    def get_hire_date(self):
        return self.__hire_date

    def set_hire_date(self, hire_date):
        self.__hire_date = hire_date

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = salary

    def get_direct_reports(self):
        return []

    def approve_leave(self, leave_request):
        raise NotImplementedError(
            "Leave approval will be implemented by Manager."
        )
