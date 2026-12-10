from exception.custom_exceptions import InvalidLeaveRequestError
from dao.leave_service import ILeaveRequestService
from util.database_context import DatabaseContext
from exception.custom_exceptions import (
    EmployeeNotFoundError,
    InvalidLeaveRequestError,
    InsufficientLeaveBalanceError,
    UnauthorizedApprovalError
)


class LeaveRequestDBService(ILeaveRequestService):

    def get_leave_request_by_id(self, leave_request_id):
        query = """
            SELECT LeaveID, EmployeeID, LeaveType,
                   StartDate, EndDate, Status
            FROM LeaveRequest
            WHERE LeaveID = ?
        """
        rows = DatabaseContext.fetch_all(query, (leave_request_id,))

        if not rows:
            raise InvalidLeaveRequestError("Leave request not found.")

        return rows[0]

    def get_all_leave_requests(self):
        query = """
            SELECT LeaveID, EmployeeID, LeaveType,
                   StartDate, EndDate, Status
            FROM LeaveRequest
        """
        return DatabaseContext.fetch_all(query)

    def add_leave_request(self, leave_request_data):
        query = """
            INSERT INTO LeaveRequest
            (EmployeeID, LeaveType, StartDate, EndDate, Status)
            OUTPUT INSERTED.LeaveID
            VALUES (?, ?, ?, ?, ?)
        """
        result = DatabaseContext.fetch_one(
            query,
            (
                leave_request_data.employee,
                leave_request_data.leave_type,
                leave_request_data.start_date,
                leave_request_data.end_date,
                leave_request_data.status
            )
        )
        return result[0]

    def update_leave_request(self, leave_request_data):
        query = """
            UPDATE LeaveRequest
            SET EmployeeID = ?, LeaveType = ?,
                StartDate = ?, EndDate = ?, Status = ?
            WHERE LeaveID = ?
        """
        result = DatabaseContext.execute_query(
            query,
            (
                leave_request_data.employee,
                leave_request_data.leave_type,
                leave_request_data.start_date,
                leave_request_data.end_date,
                leave_request_data.status,
                leave_request_data.leave_id
            )
        )

        if result == 0:
            raise InvalidLeaveRequestError("Leave request not found.")

        return True

    def delete_leave_request(self, leave_request_id):
        self.get_leave_request_by_id(leave_request_id)

        DatabaseContext.execute_query(
            "DELETE FROM LeaveRequest WHERE LeaveID = ?",
            (leave_request_id,)
        )
        return True

    def request_leave(self, leave_request_data, remaining_balance=None):
        start_date = leave_request_data.start_date
        end_date = leave_request_data.end_date
        employee_id = leave_request_data.employee
        leave_type = leave_request_data.leave_type

        if end_date < start_date:
            raise InvalidLeaveRequestError(
                "Leave end date cannot be before start date."
            )

        days = (end_date - start_date).days + 1

        overlap_query = """
            SELECT COUNT(*)
            FROM LeaveRequest
            WHERE EmployeeID = ?
              AND Status = 'Approved'
              AND StartDate <= ?
              AND EndDate >= ?
        """

        overlap = DatabaseContext.fetch_one(
            overlap_query,
            (employee_id, end_date, start_date)
        )

        if overlap[0] > 0:
            raise InvalidLeaveRequestError(
                "Leave overlaps an already approved request."
            )

        balance_query = """
            SELECT RemainingBalance
            FROM LeaveBalance
            WHERE EmployeeID = ?
              AND LeaveType = ?
        """

        balance = DatabaseContext.fetch_one(
            balance_query,
            (employee_id, leave_type)
        )

        if not balance:
            raise InsufficientLeaveBalanceError(
                "No leave balance configured for this employee and leave type."
            )

        if days > balance[0]:
            raise InsufficientLeaveBalanceError(
                f"Insufficient leave balance. Available: {balance[0]} days."
            )

        return self.add_leave_request(leave_request_data)

    def approve_leave(self, leave_request_id, manager):
        connection = DatabaseContext.get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """
                SELECT EmployeeID, LeaveType, StartDate,
                       EndDate, Status
                FROM LeaveRequest WITH (UPDLOCK, HOLDLOCK)
                WHERE LeaveID = ?
                """,
                (leave_request_id,)
            )

            request = cursor.fetchone()

            if not request:
                raise InvalidLeaveRequestError(
                    "Leave request not found."
                )

            employee_id = request[0]
            leave_type = request[1]
            start_date = request[2]
            end_date = request[3]
            status = request[4]

            if status != "Pending":
                raise InvalidLeaveRequestError(
                    "Only pending leave requests can be approved."
                )

            manager_id = manager.get_employee_id()

            cursor.execute(
                """
                SELECT ManagerID
                FROM Employee
                WHERE EmployeeID = ?
                """,
                (employee_id,)
            )

            employee = cursor.fetchone()

            if not employee:
                raise EmployeeNotFoundError("Employee not found.")

            if employee[0] != manager_id:
                raise UnauthorizedApprovalError(
                    "Only the employee's manager can approve leave."
                )

            days = (end_date - start_date).days + 1

            cursor.execute(
                """
                SELECT RemainingBalance
                FROM LeaveBalance WITH (UPDLOCK, HOLDLOCK)
                WHERE EmployeeID = ? AND LeaveType = ?
                """,
                (employee_id, leave_type)
            )

            balance = cursor.fetchone()

            if not balance:
                raise InsufficientLeaveBalanceError(
                    "Leave balance not configured."
                )

            if days > balance[0]:
                raise InsufficientLeaveBalanceError(
                    "Insufficient leave balance for approval."
                )

            cursor.execute(
                """
                UPDATE LeaveBalance
                SET RemainingBalance = RemainingBalance - ?
                WHERE EmployeeID = ? AND LeaveType = ?
                """,
                (days, employee_id, leave_type)
            )

            cursor.execute(
                """
                UPDATE LeaveRequest
                SET Status = 'Approved'
                WHERE LeaveID = ? AND Status = 'Pending'
                """,
                (leave_request_id,)
            )

            if cursor.rowcount != 1:
                raise InvalidLeaveRequestError(
                    "Leave request could not be approved."
                )

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
