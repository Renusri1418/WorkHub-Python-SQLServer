# WorkHub – Employee and HR Management System

A console-based Employee and HR Management System developed using **Python and Microsoft SQL Server** as part of the Incremental Capstone Project.

## 1. Project Overview

WorkHub is designed to simplify employee and HR operations by providing a centralized system for managing employee information, departments, plants, leave requests, timesheets, performance reviews and HR reports.

The application uses Python for business logic and Microsoft SQL Server for persistent data storage.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Microsoft SQL Server Express | Database management |
| SQL Server Management Studio (SSMS) | Database administration |
| pyodbc | Python–SQL Server connectivity |
| pytest | Unit testing |
| VS Code | Development environment |
| Git and GitHub | Version control |

## 3. Project Features

### Employee Management
- Add, view, update and delete employee records.
- Retrieve employees using their IDs.
- Maintain employee and manager relationships.
- Validate employee information.

### Department Management
- Create and manage departments.
- Retrieve department information.
- Maintain department and plant relationships.

### Plant Management
- Add, retrieve, update and delete plant records.
- Maintain plant information and locations.

### Leave Management
- Submit and manage leave requests.
- Validate leave dates.
- Prevent overlapping approved leave.
- Check available leave balances.
- Allow only authorized managers to approve leave.
- Update leave balances after successful approval.

### Timesheet Management
- Add, retrieve, update and delete timesheets.
- Submit employee working hours.
- Validate working hours and overtime.
- Reject negative hours and working hours exceeding 24 hours per day.

### Performance Review Management
- Create and manage employee performance reviews.
- Validate ratings between 1 and 5.
- Prevent duplicate reviews within the same review cycle.

### HR Reports
WorkHub provides six HR reports:

1. Departments by headcount.
2. Employees on leave today.
3. Average overtime by department.
4. Top-rated employees.
5. Pending leave approvals.
6. Salary distribution by department.

## 4. Project Architecture

The project follows a layered architecture to separate application responsibilities.

```text
WorkHub-Python-SQLServer/
│
├── entity/
│   ├── employee.py
│   ├── department.py
│   ├── plant.py
│   ├── leave_request.py
│   ├── timesheet.py
│   └── performance_review.py
│
├── dao/
│   ├── employee_db_service.py
│   ├── department_db_service.py
│   ├── plant_db_service.py
│   ├── leave_db_service.py
│   ├── timesheet_db_service.py
│   └── performance_review_db_service.py
│
├── exception/
│   └── custom_exceptions.py
│
├── util/
│   ├── property_util.py
│   ├── db_connection.py
│   └── database_context.py
│
├── main/
│   ├── main_module.py
│   ├── report_generator.py
│   └── concurrency_demo.py
│
├── tests/
│   ├── test_department_plant_service.py
│   ├── test_employee_service.py
│   ├── test_entities.py
│   ├── test_leave_service.py
│   ├── test_oop_concepts.py
│   ├── test_performance_review_service.py
│   ├── test_report_generator.py
│   └── test_timesheet_service.py
│
├── database/
│
├── config.ini
├── sprint4_review.txt
└── README.md
```

## 5. Database Design

**Database Name:** `WorkHubDB`

The application uses the following main tables:

| Table | Description |
|---|---|
| Employee | Stores employee details |
| Department | Stores department information |
| Plant | Stores plant details |
| LeaveRequest | Stores employee leave requests |
| LeaveBalance | Maintains employee leave balances |
| TimeSheet | Stores employee working hours |
| PerformanceReview | Stores employee performance reviews |

Primary keys and foreign keys maintain relationships between the database tables.

## 6. Custom Exception Handling

WorkHub uses custom exceptions to handle business rule violations.

- `InvalidLeaveRequestError`
- `InsufficientLeaveBalanceError`
- `InvalidTimesheetError`
- `UnauthorizedApprovalError`
- `DuplicateReviewError`
- `EmployeeNotFoundError`
- `CircularReportingError`
- `InvalidRatingError`

These exceptions help keep validation and error handling organized.

## 7. Installation and Setup

### Prerequisites

- Python 3.13
- Microsoft SQL Server Express
- SQL Server Management Studio
- ODBC Driver 18 for SQL Server
- Visual Studio Code

### Step 1: Clone the repository

```bash
git clone https://github.com/Renusri1418/WorkHub-Python-SQLServer.git
```

### Step 2: Open the project

```bash
cd WorkHub-Python-SQLServer
```

### Step 3: Install dependencies

```bash
pip install pyodbc pytest
```

### Step 4: Configure the database

Update `config.ini` with your SQL Server connection settings.

Example:

```ini
[DATABASE]
hostname = .\SQLEXPRESS
database = WorkHubDB
username =
password =
port =
driver = ODBC Driver 18 for SQL Server
trusted_connection = yes
encrypt = yes
trust_server_certificate = yes
```

Make sure SQL Server is running and the `WorkHubDB` database has been created and populated using the project's database scripts.

### Step 5: Run the application

```bash
python -m main.main_module
```

## 8. Running Unit Tests

Run the complete test suite:

```bash
python -m pytest -v
```

**Latest verified result: 58 tests passed.**

The test suite covers entity validation, employee services, leave management, timesheet validation, performance reviews, OOP concepts and HR reports.

## 9. Project Development – Four Sprints

| Sprint | Focus | Status |
|---|---|---|
| Sprint 1 | Database Design and SQL | Completed |
| Sprint 2 | Object-Oriented Programming | Completed |
| Sprint 3 | Advanced Programming and Exception Handling | Completed |
| Sprint 4 | Database Connectivity, Unit Testing and Integration | Completed |

## 10. Key Learning Outcomes

Through this project, the following concepts were implemented:

- Object-Oriented Programming.
- Encapsulation, inheritance, abstraction and polymorphism.
- SQL database design and relational modelling.
- CRUD operations using Python and SQL Server.
- Database connectivity using pyodbc.
- Custom exception handling.
- Unit testing using pytest.
- Business rule validation.
- Concurrent execution using Python futures.
- Git and GitHub version control.

## 11. Future Enhancements

- Develop a graphical user interface.
- Add authentication and role-based access control.
- Introduce payroll processing and payslip generation.
- Add exportable HR reports.
- Implement automated notifications for leave and performance review cycles.

## 12. Repository

**GitHub:** https://github.com/Renusri1418/WorkHub-Python-SQLServer

---

**Project:** WorkHub – Employee and HR Management System  
**Programming Language:** Python  
**Database:** Microsoft SQL Server  
**Project Type:** Incremental Capstone Project
