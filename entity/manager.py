
from entity.employee import Employee


class Manager(Employee):

    def __init__(
        self,
        employee_id=None,
        first_name=None,
        last_name=None,
        email=None,
        manager=None,
        salary=0,
        direct_reports=None
    ):
        super().__init__(
            employee_id,
            first_name,
            last_name,
            email,
            manager,
            salary
        )

        self.__direct_reports = direct_reports if direct_reports is not None else []

    def get_direct_reports(self):
        return self.__direct_reports.copy()

    def add_direct_report(self, employee):
        if employee is self:
            raise ValueError("A manager cannot report to themselves.")

        if employee not in self.__direct_reports:
            employee.set_manager(self)
            self.__direct_reports.append(employee)

    def approve_leave(self, leave_request):
        leave_request.approve()

    def conduct_review(self, employee):
        if employee not in self.__direct_reports:
            raise ValueError("Employee is not a direct report.")

        return employee
