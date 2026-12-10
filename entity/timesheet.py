from exception.custom_exceptions import InvalidTimesheetError
class Timesheet:

    def __init__(
        self,
        timesheet_id=None,
        employee=None,
        work_date=None,
        hours_worked=0,
        overtime_hours=0
    ):
        self.__timesheet_id = timesheet_id
        self.__employee = employee
        self.__work_date = work_date
        self.__hours_worked = hours_worked
        self.__overtime_hours = overtime_hours

        self.validate_hours()

    @property
    def timesheet_id(self):
        return self.__timesheet_id

    @property
    def employee(self):
        return self.__employee

    @property
    def work_date(self):
        return self.__work_date

    @work_date.setter
    def work_date(self, value):
        self.__work_date = value

    @property
    def hours_worked(self):
        return self.__hours_worked

    @hours_worked.setter
    def hours_worked(self, value):
        if value < 0 or value > 24:
            raise InvalidTimesheetError(
                "Hours worked must be between 0 and 24."
            )
        self.__hours_worked = value

    @property
    def overtime_hours(self):
        return self.__overtime_hours

    @overtime_hours.setter
    def overtime_hours(self, value):
        if value < 0:
            raise InvalidTimesheetError(
                "Overtime hours cannot be negative."
            )
        self.__overtime_hours = value

    def validate_hours(self):
        if self.__hours_worked < 0 or self.__hours_worked > 24:
            raise InvalidTimesheetError(
                "Hours worked must be between 0 and 24."
            )

        if self.__overtime_hours < 0:
            raise InvalidTimesheetError(
                "Overtime hours cannot be negative."
            )

        return True
