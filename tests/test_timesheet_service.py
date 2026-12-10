
import unittest
from datetime import date

from dao.timesheet_service_impl import TimesheetService
from entity.timesheet import Timesheet
from entity.employee import Employee
from exception.custom_exceptions import InvalidTimesheetError


class TestTimesheetService(unittest.TestCase):

    def setUp(self):
        self.service = TimesheetService()
        self.employee = Employee(
            employee_id=1,
            first_name="Arun",
            last_name="Kumar"
        )

    def test_valid_timesheet(self):
        timesheet = Timesheet(
            1, self.employee, date.today(), 8, 2
        )
        self.service.submit_timesheet(timesheet)
        self.assertEqual(len(self.service.get_all_timesheets()), 1)

    def test_invalid_hours(self):
        with self.assertRaises(ValueError):
            Timesheet(
                2, self.employee, date.today(), -1, 0
            )

    def test_hours_above_24(self):
        with self.assertRaises(ValueError):
            Timesheet(
                3, self.employee, date.today(), 24.5, 0
            )

    def test_get_timesheet(self):
        timesheet = Timesheet(
            4, self.employee, date.today(), 8, 1
        )
        self.service.submit_timesheet(timesheet)
        result = self.service.get_timesheet_by_id(4)
        self.assertEqual(result.timesheet_id, 4)

    def test_delete_timesheet(self):
        timesheet = Timesheet(
            5, self.employee, date.today(), 8, 0
        )
        self.service.submit_timesheet(timesheet)
        self.service.delete_timesheet(5)
        self.assertEqual(len(self.service.get_all_timesheets()), 0)

    def test_timesheet_not_found(self):
        with self.assertRaises(InvalidTimesheetError):
            self.service.get_timesheet_by_id(99)



    def test_invalid_timesheet_custom_exception(self):
        from entity.timesheet import Timesheet
        from exception.custom_exceptions import InvalidTimesheetError

        timesheet = Timesheet.__new__(Timesheet)
        timesheet._Timesheet__hours_worked = 25
        timesheet._Timesheet__overtime_hours = 0

        with self.assertRaises(InvalidTimesheetError):
            self.service.submit_timesheet(timesheet)




if __name__ == "__main__":
    unittest.main()
