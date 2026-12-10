from exception.custom_exceptions import InvalidLeaveRequestError
class LeaveRequest:

    def __init__(
        self,
        leave_id=None,
        employee=None,
        leave_type=None,
        start_date=None,
        end_date=None,
        status="Pending"
    ):
        self.__leave_id = leave_id
        self.__employee = employee
        self.__leave_type = leave_type
        self.__start_date = start_date
        self.__end_date = end_date
        self.__status = status

        self.validate_dates()

    @property
    def leave_id(self):
        return self.__leave_id

    @property
    def employee(self):
        return self.__employee

    @property
    def leave_type(self):
        return self.__leave_type

    @property
    def start_date(self):
        return self.__start_date

    @property
    def end_date(self):
        return self.__end_date

    @property
    def status(self):
        return self.__status

    def validate_dates(self):
        if self.__start_date is None or self.__end_date is None:
            return

        if self.__end_date < self.__start_date:
            raise InvalidLeaveRequestError(
                "End date cannot be before start date."
            )

    def approve(self):
        self.__status = "Approved"

    def reject(self):
        self.__status = "Rejected"

    def calculate_days(self):
        self.validate_dates()

        if self.__start_date is None or self.__end_date is None:
            raise ValueError("Leave dates are required.")

        return (self.__end_date - self.__start_date).days + 1

    def validate_no_overlap(self, existing_requests):
        for request in existing_requests:
            if request.status != "Approved":
                continue

            if request.employee != self.__employee:
                continue

            overlaps = (
                self.__start_date <= request.end_date
                and self.__end_date >= request.start_date
            )

            if overlaps:
                raise InvalidLeaveRequestError(
                    "Leave overlaps an already-approved request."
                )
