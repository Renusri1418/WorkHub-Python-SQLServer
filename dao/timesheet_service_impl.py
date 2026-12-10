
from dao.timesheet_service import ITimesheetService
from exception.custom_exceptions import (
    InvalidTimesheetError
)


class TimesheetService(ITimesheetService):

    def __init__(self):
        self._timesheets = {}

    def get_timesheet_by_id(self, timesheet_id):
        if timesheet_id not in self._timesheets:
            raise InvalidTimesheetError(
                f"Timesheet {timesheet_id} not found."
            )
        return self._timesheets[timesheet_id]

    def get_all_timesheets(self):
        return list(self._timesheets.values())

    def add_timesheet(self, timesheet_data):
        timesheet_id = timesheet_data.timesheet_id

        if timesheet_id is None:
            raise InvalidTimesheetError(
                "Timesheet ID is required."
            )

        if timesheet_id in self._timesheets:
            raise InvalidTimesheetError(
                "Timesheet ID already exists."
            )

        self._timesheets[timesheet_id] = timesheet_data
        return timesheet_data

    def update_timesheet(self, timesheet_data):
        timesheet_id = timesheet_data.timesheet_id

        if timesheet_id not in self._timesheets:
            raise InvalidTimesheetError(
                f"Timesheet {timesheet_id} not found."
            )

        self.submit_timesheet(timesheet_data, update=True)
        return timesheet_data

    def delete_timesheet(self, timesheet_id):
        timesheet = self.get_timesheet_by_id(timesheet_id)
        del self._timesheets[timesheet_id]
        return timesheet

    def submit_timesheet(self, timesheet_data, update=False):
        try:
            timesheet_data.validate_hours()
        except (ValueError, TypeError) as error:
            raise InvalidTimesheetError(str(error)) from error

        if update:
            self._timesheets[timesheet_data.timesheet_id] = timesheet_data
        else:
            self.add_timesheet(timesheet_data)

        return timesheet_data
