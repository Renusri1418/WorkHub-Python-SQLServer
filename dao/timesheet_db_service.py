
from dao.timesheet_service import ITimesheetService
from util.database_context import DatabaseContext
from exception.custom_exceptions import InvalidTimesheetError


class TimesheetDBService(ITimesheetService):

    def get_timesheet_by_id(self, timesheet_id):
        query = """
            SELECT TimeSheetID, EmployeeID, WorkDate,
                   HoursWorked, OvertimeHours
            FROM TimeSheet WHERE TimeSheetID = ?
        """
        rows = DatabaseContext.fetch_all(query, (timesheet_id,))
        if not rows:
            raise InvalidTimesheetError("Timesheet not found.")
        return rows[0]

    def get_all_timesheets(self):
        return DatabaseContext.fetch_all(
            "SELECT TimeSheetID, EmployeeID, WorkDate, HoursWorked, OvertimeHours FROM TimeSheet"
        )

    def add_timesheet(self, timesheet_data):
        timesheet_data.validate_hours()
        query = """
            INSERT INTO TimeSheet
            (EmployeeID, WorkDate, HoursWorked, OvertimeHours)
            OUTPUT INSERTED.TimeSheetID
            VALUES (?, ?, ?, ?)
        """
        result = DatabaseContext.fetch_one(
            query,
            (
                timesheet_data.employee,
                timesheet_data.work_date,
                timesheet_data.hours_worked,
                timesheet_data.overtime_hours
            )
        )
        return result[0]

    def update_timesheet(self, timesheet_data):
        timesheet_data.validate_hours()
        query = """
            UPDATE TimeSheet
            SET EmployeeID=?, WorkDate=?,
                HoursWorked=?, OvertimeHours=?
            WHERE TimeSheetID=?
        """
        result = DatabaseContext.execute_query(
            query,
            (
                timesheet_data.employee,
                timesheet_data.work_date,
                timesheet_data.hours_worked,
                timesheet_data.overtime_hours,
                timesheet_data.timesheet_id
            )
        )
        if result == 0:
            raise InvalidTimesheetError("Timesheet not found.")
        return True

    def delete_timesheet(self, timesheet_id):
        self.get_timesheet_by_id(timesheet_id)
        DatabaseContext.execute_query(
            "DELETE FROM TimeSheet WHERE TimeSheetID=?",
            (timesheet_id,)
        )
        return True

    def submit_timesheet(self, timesheet_data):
        return self.add_timesheet(timesheet_data)
