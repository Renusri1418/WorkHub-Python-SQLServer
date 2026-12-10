
from dao.leave_service import ILeaveRequestService
from exception.custom_exceptions import (
    InvalidLeaveRequestError,
    InsufficientLeaveBalanceError,
    UnauthorizedApprovalError,
    EmployeeNotFoundError
)


class LeaveRequestService(ILeaveRequestService):

    def __init__(self):
        self._leave_requests = {}

    def get_leave_request_by_id(self, leave_request_id):
        request = self._leave_requests.get(leave_request_id)

        if request is None:
            raise EmployeeNotFoundError(
                f"Leave request with ID {leave_request_id} not found."
            )

        return request

    def get_all_leave_requests(self):
        return list(self._leave_requests.values())

    def add_leave_request(self, leave_request_data):
        leave_id = leave_request_data.leave_id

        if leave_id is None:
            raise InvalidLeaveRequestError(
                "Leave request ID is required."
            )

        if leave_id in self._leave_requests:
            raise InvalidLeaveRequestError(
                "Leave request ID already exists."
            )

        self._leave_requests[leave_id] = leave_request_data
        return leave_request_data

    def update_leave_request(self, leave_request_data):
        leave_id = leave_request_data.leave_id

        if leave_id not in self._leave_requests:
            raise InvalidLeaveRequestError(
                f"Leave request {leave_id} not found."
            )

        self._leave_requests[leave_id] = leave_request_data
        return leave_request_data

    def delete_leave_request(self, leave_request_id):
        request = self.get_leave_request_by_id(leave_request_id)
        del self._leave_requests[leave_request_id]
        return request

    def request_leave(self, leave_request_data, remaining_balance):
        try:
            leave_request_data.validate_dates()
            requested_days = leave_request_data.calculate_days()

            leave_request_data.validate_no_overlap(
                self.get_all_leave_requests()
            )

        except (ValueError, TypeError) as error:
            raise InvalidLeaveRequestError(str(error)) from error

        if requested_days > remaining_balance:
            raise InsufficientLeaveBalanceError(
                f"Requested {requested_days} days, "
                f"but only {remaining_balance} days remain."
            )

        self.add_leave_request(leave_request_data)
        return leave_request_data

    def approve_leave(self, leave_request_id, manager):
        request = self.get_leave_request_by_id(leave_request_id)

        if manager is None or request.employee.get_manager() is not manager:
            raise UnauthorizedApprovalError(
                "Only the employee's assigned manager can approve leave."
            )

        if request.status != "Pending":
            raise InvalidLeaveRequestError(
                "Only pending leave requests can be approved."
            )

        manager.approve_leave(request)
        return request
