
from abc import ABC, abstractmethod


class TimesheetService(ABC):

    @abstractmethod
    def add_timesheet(self, timesheet):
        pass

    @abstractmethod
    def get_timesheet_by_id(self, timesheet_id):
        pass

    @abstractmethod
    def update_timesheet(self, timesheet):
        pass

    @abstractmethod
    def delete_timesheet(self, timesheet_id):
        pass

    @abstractmethod
    def get_employee_timesheets(self, employee_id):
        pass
