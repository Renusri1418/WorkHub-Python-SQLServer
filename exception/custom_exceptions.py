
class InvalidLeaveRequestError(ValueError):
    """Raised when a leave request has invalid dates or overlaps approved leave."""
    pass


class InsufficientLeaveBalanceError(Exception):
    """Raised when an employee requests more leave than their available balance."""
    pass


class InvalidTimesheetError(ValueError):
    """Raised when timesheet hours are invalid."""
    pass


class UnauthorizedApprovalError(Exception):
    """Raised when someone other than the employee's manager approves leave."""
    pass


class DuplicateReviewError(Exception):
    """Raised when an employee receives duplicate reviews in the same cycle."""
    pass


class EmployeeNotFoundError(Exception):
    """Raised when an employee ID cannot be found."""
    pass


class CircularReportingError(Exception):
    """Raised when assigning a manager creates a reporting cycle."""
    pass

class DepartmentNotFoundError(Exception):
    """Raised when a department ID cannot be found."""
    pass

class InvalidRatingError(ValueError):
    """Raised when a performance review rating is outside the valid range."""
    pass