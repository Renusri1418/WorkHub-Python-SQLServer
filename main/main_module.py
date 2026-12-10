
from datetime import datetime
import subprocess
import sys

from dao.employee_db_service import EmployeeDBService
from dao.department_db_service import DepartmentDBService
from dao.plant_db_service import PlantDBService
from dao.leave_db_service import LeaveRequestDBService
from dao.timesheet_db_service import TimesheetDBService
from dao.performance_review_db_service import PerformanceReviewDBService

from entity.employee import Employee
from entity.department import Department
from entity.plant import Plant
from entity.leave_request import LeaveRequest
from entity.timesheet import Timesheet
from entity.performance_review import PerformanceReview

from main.report_generator import ReportGenerator


class MainModule:

    def __init__(self):
        self.employee_service = EmployeeDBService()
        self.department_service = DepartmentDBService()
        self.plant_service = PlantDBService()
        self.leave_service = LeaveRequestDBService()
        self.timesheet_service = TimesheetDBService()
        self.review_service = PerformanceReviewDBService()

    @staticmethod
    def read_int(message):
        return int(input(message))

    @staticmethod
    def read_date(message):
        return datetime.strptime(
            input(message), "%Y-%m-%d"
        ).date()

    def employee_menu(self):
        print("\n1. Get employee by ID")
        print("2. Get all employees")
        print("3. Add employee")
        print("4. Update employee")
        print("5. Delete employee")
        print("6. Assign manager")

        choice = input("Choice: ")

        if choice == "1":
            print(self.employee_service.get_employee_by_id(
                self.read_int("Employee ID: ")
            ))

        elif choice == "2":
            for row in self.employee_service.get_all_employees():
                print(row)

        elif choice == "3":
            employee = Employee(
                first_name=input("First name: "),
                last_name=input("Last name: "),
                email=input("Email: "),
                department_id=self.read_int("Department ID: "),
                hire_date=self.read_date("Hire date (YYYY-MM-DD): "),
                salary=float(input("Salary: "))
            )
            print("Created Employee ID:",
                  self.employee_service.add_employee(employee))

        elif choice == "4":
            employee_id = self.read_int("Employee ID: ")
            old = self.employee_service.get_employee_by_id(employee_id)

            employee = Employee(
                employee_id=employee_id,
                first_name=input("First name: "),
                last_name=input("Last name: "),
                email=input("Email: "),
                department_id=self.read_int("Department ID: "),
                hire_date=old.HireDate,
                salary=float(input("Salary: "))
            )
            self.employee_service.update_employee(employee)
            print("Employee updated.")

        elif choice == "5":
            self.employee_service.delete_employee(
                self.read_int("Employee ID: ")
            )
            print("Employee deleted.")

        elif choice == "6":
            employee_id = self.read_int("Employee ID: ")
            manager_id = self.read_int("Manager ID: ")
            self.employee_service.assign_manager(employee_id, manager_id)
            print("Manager assigned.")

    def department_menu(self):
        print("\n1. Get department by ID")
        print("2. Get all departments")
        print("3. Add department")
        print("4. Update department")
        print("5. Delete department")

        choice = input("Choice: ")

        if choice == "1":
            print(self.department_service.get_department_by_id(
                self.read_int("Department ID: ")
            ))

        elif choice == "2":
            for row in self.department_service.get_all_departments():
                print(row)

        elif choice == "3":
            department = Department(
                department_name=input("Department name: "),
                plant_id=self.read_int("Plant ID: ")
            )
            print("Created Department ID:",
                  self.department_service.add_department(department))

        elif choice == "4":
            department = Department(
                department_id=self.read_int("Department ID: "),
                department_name=input("New name: "),
                plant_id=self.read_int("Plant ID: ")
            )
            self.department_service.update_department(department)
            print("Department updated.")

        elif choice == "5":
            self.department_service.delete_department(
                self.read_int("Department ID: ")
            )
            print("Department deleted.")

    def plant_menu(self):
        print("\n1. Get plant by ID")
        print("2. Get all plants")
        print("3. Add plant")
        print("4. Update plant")
        print("5. Delete plant")

        choice = input("Choice: ")

        if choice == "1":
            print(self.plant_service.get_plant_by_id(
                self.read_int("Plant ID: ")
            ))

        elif choice == "2":
            for row in self.plant_service.get_all_plants():
                print(row)

        elif choice == "3":
            plant = Plant(
                None,
                input("Plant name: "),
                input("City: ")
            )
            print("Created Plant ID:",
                  self.plant_service.add_plant(plant))

        elif choice == "4":
            plant = Plant(
                self.read_int("Plant ID: "),
                input("Plant name: "),
                input("City: ")
            )
            self.plant_service.update_plant(plant)
            print("Plant updated.")

        elif choice == "5":
            self.plant_service.delete_plant(
                self.read_int("Plant ID: ")
            )
            print("Plant deleted.")

    def leave_menu(self):
        print("\n1. Get leave request by ID")
        print("2. Get all leave requests")
        print("3. Add leave request")
        print("4. Update leave request")
        print("5. Delete leave request")
        print("6. Request leave")
        print("7. Approve leave")

        choice = input("Choice: ")

        if choice == "1":
            print(self.leave_service.get_leave_request_by_id(
                self.read_int("Leave ID: ")
            ))

        elif choice == "2":
            for row in self.leave_service.get_all_leave_requests():
                print(row)

        elif choice in ("3", "4", "6"):
            leave_id = None
            if choice == "4":
                leave_id = self.read_int("Leave ID: ")

            employee_id = self.read_int("Employee ID: ")
            leave_type = input("Leave type: ")
            start = self.read_date("Start date (YYYY-MM-DD): ")
            end = self.read_date("End date (YYYY-MM-DD): ")

            leave = LeaveRequest(
                leave_id=leave_id,
                employee=employee_id,
                leave_type=leave_type,
                start_date=start,
                end_date=end
            )

            if choice == "3":
                print("Created Leave ID:",
                      self.leave_service.add_leave_request(leave))

            elif choice == "4":
                self.leave_service.update_leave_request(leave)
                print("Leave request updated.")

            else:
                balance = int(input("Remaining leave balance: "))
                print("Created Leave ID:",
                      self.leave_service.request_leave(leave, balance))

        elif choice == "5":
            self.leave_service.delete_leave_request(
                self.read_int("Leave ID: ")
            )
            print("Leave request deleted.")

        elif choice == "7":
            leave_id = self.read_int("Leave ID: ")
            manager_id = self.read_int("Manager ID: ")
            manager = Employee(employee_id=manager_id)
            self.leave_service.approve_leave(leave_id, manager)
            print("Leave approved.")

    def timesheet_menu(self):
        print("\n1. Get timesheet by ID")
        print("2. Get all timesheets")
        print("3. Add timesheet")
        print("4. Update timesheet")
        print("5. Delete timesheet")
        print("6. Submit timesheet")

        choice = input("Choice: ")

        if choice == "1":
            print(self.timesheet_service.get_timesheet_by_id(
                self.read_int("Timesheet ID: ")
            ))

        elif choice == "2":
            for row in self.timesheet_service.get_all_timesheets():
                print(row)

        elif choice in ("3", "4", "6"):
            timesheet_id = None
            if choice == "4":
                timesheet_id = self.read_int("Timesheet ID: ")

            timesheet = Timesheet(
                timesheet_id=timesheet_id,
                employee=self.read_int("Employee ID: "),
                work_date=self.read_date("Work date (YYYY-MM-DD): "),
                hours_worked=float(input("Hours worked: ")),
                overtime_hours=float(input("Overtime hours: "))
            )

            if choice == "3":
                print("Created Timesheet ID:",
                      self.timesheet_service.add_timesheet(timesheet))
            elif choice == "4":
                self.timesheet_service.update_timesheet(timesheet)
                print("Timesheet updated.")
            else:
                print("Submitted Timesheet ID:",
                      self.timesheet_service.submit_timesheet(timesheet))

        elif choice == "5":
            self.timesheet_service.delete_timesheet(
                self.read_int("Timesheet ID: ")
            )
            print("Timesheet deleted.")

    def review_menu(self):
        print("\n1. Get review by ID")
        print("2. Get all reviews")
        print("3. Add review")
        print("4. Update review")
        print("5. Delete review")

        choice = input("Choice: ")

        if choice == "1":
            print(self.review_service.get_performance_review_by_id(
                self.read_int("Review ID: ")
            ))

        elif choice == "2":
            for row in self.review_service.get_all_performance_reviews():
                print(row)

        elif choice in ("3", "4"):
            review_id = None
            if choice == "4":
                review_id = self.read_int("Review ID: ")

            review = PerformanceReview(
                review_id=review_id,
                employee=self.read_int("Employee ID: "),
                reviewer=self.read_int("Reviewer ID: "),
                rating=int(input("Rating (1-5): ")),
                comments=input("Comments: ")
            )

            if choice == "3":
                print("Created Review ID:",
                      self.review_service.add_performance_review(review))
            else:
                self.review_service.update_performance_review(review)
                print("Review updated.")

        elif choice == "5":
            self.review_service.delete_performance_review(
                self.read_int("Review ID: ")
            )
            print("Review deleted.")

    def domain_menu(self):
        print("\nDomain operations")
        print("1. Validate leave dates")
        print("2. Calculate leave days")
        print("3. Validate timesheet hours")
        print("4. Validate performance rating")
        print("5. Validate employee salary")

        choice = input("Choice: ")

        if choice == "1" or choice == "2":
            leave = LeaveRequest(
                employee=1,
                leave_type="Annual",
                start_date=self.read_date("Start date: "),
                end_date=self.read_date("End date: ")
            )
            if choice == "1":
                leave.validate_dates()
                print("Leave dates are valid.")
            else:
                print("Leave days:", leave.calculate_days())

        elif choice == "3":
            hours = float(input("Hours worked: "))
            overtime = float(input("Overtime hours: "))
            Timesheet(hours_worked=hours, overtime_hours=overtime)
            print("Timesheet hours are valid.")

        elif choice == "4":
            review = PerformanceReview(
                rating=int(input("Rating (1-5): "))
            )
            print("Rating is valid.")

        elif choice == "5":
            employee = Employee(
                first_name="Test",
                last_name="Employee",
                salary=float(input("Salary: "))
            )
            print("Salary is valid:", employee.get_salary())

    def reports_menu(self):
        employees = self.employee_service.get_all_employees()
        leaves = self.leave_service.get_all_leave_requests()
        timesheets = self.timesheet_service.get_all_timesheets()
        reviews = self.review_service.get_all_performance_reviews()

        employee_dicts = [
            {
                "department_id": row.DepartmentID,
                "salary": row.Salary,
                "employee_id": row.EmployeeID
            }
            for row in employees
        ]

        leave_dicts = [
            {
                "status": row.Status,
                "start_date": row.StartDate,
                "end_date": row.EndDate
            }
            for row in leaves
        ]

        timesheet_dicts = [
            {
                "employee": {"employee_id": row.EmployeeID},
                "overtime_hours": row.OvertimeHours
            }
            for row in timesheets
        ]

        review_dicts = [
            {
                "employee": row.EmployeeID,
                "rating": row.Rating
            }
            for row in reviews
        ]

        print("\n1. Departments by headcount")
        print("2. Employees on leave today")
        print("3. Average overtime by department")
        print("4. Top-rated employees")
        print("5. Pending leave approvals")
        print("6. Salary distribution by department")

        choice = input("Choice: ")

        if choice == "1":
            print(ReportGenerator.get_departments_by_headcount(employee_dicts))

        elif choice == "2":
            print(ReportGenerator.get_employees_on_leave_today(leave_dicts))

        elif choice == "3":
            dept_lookup = {
                row.EmployeeID: row.DepartmentID for row in employees
            }
            print(ReportGenerator.get_average_overtime_by_department(
                timesheet_dicts, dept_lookup
            ))

        elif choice == "4":
            print(ReportGenerator.get_top_rated_employees(
                review_dicts, 5
            ))

        elif choice == "5":
            pending = [
                {
                    "leave_id": row.LeaveID,
                    "employee_id": row.EmployeeID,
                    "start_date": row.StartDate,
                    "end_date": row.EndDate,
                    "status": row.Status
                }
                for row in leaves if row.Status == "Pending"
            ]
            print("Pending leave requests:", pending)

        elif choice == "6":
            print(ReportGenerator.get_salary_distribution_by_department(
                employee_dicts
            ))

        else:
            print("Invalid report choice.")



    def run_concurrency_demo(self):
        subprocess.run(
            [sys.executable, "main/concurrency_demo.py"],
            check=False
        )

    def main(self):
        while True:
            try:
                print("\n========== WORKHUB ==========")
                print("1. Employee operations")
                print("2. Department operations")
                print("3. Plant operations")
                print("4. Leave Request operations")
                print("5. Timesheet operations")
                print("6. Performance Review operations")
                print("7. Domain operations")
                print("8. Reports")
                print("9. Concurrency demo")
                print("0. Exit")

                choice = input("Enter your choice: ")

                menus = {
                    "1": self.employee_menu,
                    "2": self.department_menu,
                    "3": self.plant_menu,
                    "4": self.leave_menu,
                    "5": self.timesheet_menu,
                    "6": self.review_menu,
                    "7": self.domain_menu,
                    "8": self.reports_menu,
                    "9": self.run_concurrency_demo
                }

                if choice == "0":
                    print("Thank you for using WorkHub!")
                    break

                action = menus.get(choice)

                if action:
                    action()
                else:
                    print("Invalid menu choice.")

            except Exception as error:
                print("Error:", error)


if __name__ == "__main__":
    MainModule().main()
