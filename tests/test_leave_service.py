
import unittest
from datetime import date, timedelta

from dao.leave_service_impl import LeaveRequestService
from entity.employee import Employee
from entity.manager import Manager
from entity.leave_request import LeaveRequest
from exception.custom_exceptions import (
    InvalidLeaveRequestError,
    InsufficientLeaveBalanceError,
    UnauthorizedApprovalError
)


class TestLeaveRequestService(unittest.TestCase):

    def setUp(self):
        self.service = LeaveRequestService()

        self.manager = Manager(
            employee_id=1,
            first_name="Manager",
            last_name="One"
        )

        self.employee = Employee(
            employee_id=2,
            first_name="Employee",
            last_name="One"
        )

        self.manager.add_direct_report(self.employee)

    def test_valid_leave_request(self):
        request = LeaveRequest(
            leave_id=101,
            employee=self.employee,
            leave_type="Casual",
            start_date=date.today(),
            end_date=date.today() + timedelta(days=2)
        )

        result = self.service.request_leave(request, 5)
        self.assertEqual(result.status, "Pending")

    def test_invalid_date_range(self):
        request = LeaveRequest.__new__(LeaveRequest)
        request._LeaveRequest__leave_id = 102
        request._LeaveRequest__employee = self.employee
        request._LeaveRequest__leave_type = "Casual"
        request._LeaveRequest__start_date = date.today()
        request._LeaveRequest__end_date = date.today() - timedelta(days=1)
        request._LeaveRequest__status = "Pending"

        with self.assertRaises(InvalidLeaveRequestError):
            self.service.request_leave(request, 5)

    def test_insufficient_balance(self):
        request = LeaveRequest(
            leave_id=103,
            employee=self.employee,
            leave_type="Casual",
            start_date=date.today(),
            end_date=date.today() + timedelta(days=4)
        )

        with self.assertRaises(InsufficientLeaveBalanceError):
            self.service.request_leave(request, 2)

    def test_unauthorized_approval(self):
        request = LeaveRequest(
            leave_id=104,
            employee=self.employee,
            leave_type="Casual",
            start_date=date.today(),
            end_date=date.today()
        )
        self.service.add_leave_request(request)

        another_manager = Manager(
            employee_id=3,
            first_name="Other",
            last_name="Manager"
        )

        with self.assertRaises(UnauthorizedApprovalError):
            self.service.approve_leave(104, another_manager)

    def test_authorized_approval(self):
        request = LeaveRequest(
            leave_id=105,
            employee=self.employee,
            leave_type="Casual",
            start_date=date.today(),
            end_date=date.today()
        )
        self.service.add_leave_request(request)

        result = self.service.approve_leave(105, self.manager)
        self.assertEqual(result.status, "Approved")

    def test_overlapping_approved_leave(self):
        existing = LeaveRequest(
            leave_id=106,
            employee=self.employee,
            leave_type="Casual",
            start_date=date.today(),
            end_date=date.today() + timedelta(days=2)
        )
        existing.approve()
        self.service.add_leave_request(existing)

        new_request = LeaveRequest(
            leave_id=107,
            employee=self.employee,
            leave_type="Casual",
            start_date=date.today() + timedelta(days=1),
            end_date=date.today() + timedelta(days=3)
        )

        with self.assertRaises(InvalidLeaveRequestError):
            self.service.request_leave(new_request, 5)


if __name__ == "__main__":
    unittest.main()
