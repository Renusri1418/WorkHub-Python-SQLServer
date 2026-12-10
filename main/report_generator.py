
from collections import defaultdict
from datetime import date


class ReportGenerator:

    @staticmethod
    def _get_value(obj, attribute, getter=None):
        """Read a value from an object or dictionary."""
        if isinstance(obj, dict):
            return obj.get(attribute)

        if hasattr(obj, attribute):
            return getattr(obj, attribute)

        if getter and hasattr(obj, getter):
            return getattr(obj, getter)()

        return None

    @classmethod
    def get_departments_by_headcount(cls, employees):
        """Group employees by department and sort by headcount."""
        counts = defaultdict(int)

        for employee in employees:
            department = cls._get_value(
                employee, "department", "get_department"
            )

            if department is None:
                department = cls._get_value(
                    employee, "department_id", "get_department_id"
                )

            if department is not None:
                counts[department] += 1

        return sorted(
            [
                {"department": department, "headcount": count}
                for department, count in counts.items()
            ],
            key=lambda item: item["headcount"],
            reverse=True
        )

    @classmethod
    def get_employees_on_leave_today(cls, requests):
        """Return approved leave requests that include today's date."""
        today = date.today()
        result = []

        for request in requests:
            status = cls._get_value(request, "status", "get_status")
            start_date = cls._get_value(
                request, "start_date", "get_start_date"
            )
            end_date = cls._get_value(
                request, "end_date", "get_end_date"
            )

            if (
                status == "Approved"
                and start_date is not None
                and end_date is not None
                and start_date <= today <= end_date
            ):
                result.append(request)

        return result

    @classmethod
    def get_average_overtime_by_department(
        cls, timesheets, dept_lookup
    ):
        """Calculate average overtime for each department."""
        overtime_totals = defaultdict(float)
        counts = defaultdict(int)

        for timesheet in timesheets:
            employee = cls._get_value(
                timesheet, "employee", "get_employee"
            )

            employee_id = cls._get_value(
                employee, "employee_id", "get_employee_id"
            )

            department = dept_lookup.get(employee_id)

            if department is None:
                continue

            overtime = cls._get_value(
                timesheet, "overtime_hours", "get_overtime_hours"
            )

            if overtime is not None:
                overtime_totals[department] += float(overtime)
                counts[department] += 1

        return {
            department: overtime_totals[department] / counts[department]
            for department in counts
        }

    @classmethod
    def get_top_rated_employees(cls, reviews, top_n):
        """Return employees with the highest average review ratings."""
        ratings = defaultdict(list)

        for review in reviews:
            employee = cls._get_value(
                review, "employee", "get_employee"
            )
            rating = cls._get_value(review, "rating", "get_rating")

            if employee is not None and rating is not None:
                ratings[employee].append(float(rating))

        averages = [
            {
                "employee": employee,
                "average_rating": sum(values) / len(values)
            }
            for employee, values in ratings.items()
        ]

        averages.sort(
            key=lambda item: item["average_rating"],
            reverse=True
        )

        return averages[:max(0, top_n)]

    @classmethod
    def get_pending_leave_approvals(cls, requests, manager):
        """Return pending leave requests from a manager's direct reports."""

        if manager is None:
            return []

        direct_reports = manager.get_direct_reports()
        result = []

        for request in requests:
            status = cls._get_value(request, "status", "get_status")
            employee = cls._get_value(
                request, "employee", "get_employee"
            )

            if status == "Pending" and employee in direct_reports:
                result.append(request)

        return result

    @classmethod
    def get_salary_distribution_by_department(cls, employees):
        """Calculate minimum, maximum and average salary per department."""
        salaries = defaultdict(list)

        for employee in employees:
            department = cls._get_value(
                employee, "department", "get_department"
            )

            if department is None:
                department = cls._get_value(
                    employee, "department_id", "get_department_id"
                )

            salary = cls._get_value(
                employee, "salary", "get_salary"
            )

            if department is not None and salary is not None:
                salaries[department].append(float(salary))

        return {
            department: {
                "minimum": min(values),
                "maximum": max(values),
                "average": sum(values) / len(values)
            }
            for department, values in salaries.items()
            if values
        }
