# WorkHub – Employee and HR Management System

A console-based **Employee and HR Management System** built in **Python 3.13** for **Ferrovia Industrial Group**, replacing fragmented paper forms and Excel spreadsheets with a normalized SQL database, object-oriented domain model, concurrent processing, and comprehensive unit testing.

---

## 📋 Table of Contents
1. [Project Overview](#-project-overview)
2. [Tech Stack](#-tech-stack)
3. [Project Structure](#-project-structure)
4. [Database Design (ER Diagram & Schema)](#-database-design-er-diagram--schema)
5. [Key Features & Business Rules](#-key-features--business-rules)
6. [Setup & Installation](#-setup--installation)
7. [Running the Application & Tests](#-running-the-application--tests)
8. [Sprint Deliverables Checklist](#-sprint-deliverables-checklist)

---

## 🎯 Project Overview
WorkHub streamlines core HR operations across Ferrovia Industrial Group's four manufacturing plants (1,200+ employees) through a menu-driven console interface:
* **Leave Management:** Single authoritative leave balance tracking and manager approval workflow.
* **Payroll Inputs:** Automated, auditable payroll input aggregation from daily timesheets.
* **Review Cycle Visibility:** Company-wide tracking of employee performance reviews and ratings.
* **Reporting Hierarchy:** Accurate, queryable manager–direct report hierarchy with cycle detection.

---

## 🛠 Tech Stack
* **Language:** Python 3.13
* **Database:** MySQL 8.0 / SQL Server (`WorkHubDB`)
* **Database Connectivity:** `mysql-connector-python` / `pyodbc` (with parameterized queries)
* **Configuration:** `configparser` (`config.ini` / `db.properties`)
* **Concurrency:** `concurrent.futures` (`ThreadPoolExecutor`) / `asyncio`
* **Testing & Mocking:** `pytest` / `unittest` & `unittest.mock`

---

## 📂 Project Structure
The codebase follows a strict layered architecture:

```text
WorkHub/
├── docs/
│   ├── WorkHub_ER_Diagram.drawio   # Editable draw.io ER diagram
│   └── WorkHub_ER_Diagram.png      # Exported ER diagram image
├── sql/
│   ├── schema.sql                  # DDL scripts for WorkHubDB
│   └── seed_data.sql               # Sample data (10+ rows/table, 200+ in Timesheet)
├── entity/
│   ├── __init__.py
│   ├── employee.py                 # Employee & Manager (inheritance)
│   ├── department.py               # Department entity
│   ├── plant.py                    # Plant entity
│   ├── leave_request.py            # LeaveRequest entity & date validations
│   ├── timesheet.py                # Timesheet entity & hour validations
│   ├── performance_review.py       # PerformanceReview entity
│   └── payroll_record.py           # PayrollRecord entity
├── dao/
│   ├── __init__.py
│   ├── database_context.py         # Database connection & transaction context
│   ├── i_employee_service.py       # Abstract Base Class (ABC) interfaces
│   ├── employee_service.py         # Concrete DAO/Service implementations
│   ├── department_service.py
│   ├── plant_service.py
│   ├── leave_request_service.py
│   ├── timesheet_service.py
│   ├── performance_review_service.py
│   └── report_generator.py         # Analytics & reporting methods
├── exception/
│   ├── __init__.py
│   └── custom_exceptions.py        # 7 domain-specific custom Error classes
├── util/
│   ├── __init__.py
│   ├── property_util.py            # Reads connection details from config.ini
│   └── db_connection.py            # Singleton/static DB connection manager
├── main/
│   ├── __init__.py
│   └── main_module.py              # Menu-driven console application entry point
├── tests/
│   ├── __init__.py
│   └── test_workhub.py             # Unit tests (TC01–TC10+) with mocked DAOs
├── config.ini                      # Database connection settings (excluded from Git)
├── requirements.txt                # Project dependencies
└── README.md
```

---

## 🗄 Database Design (ER Diagram & Schema)

### Entity-Relationship Diagram
![WorkHub ER Diagram](docs/WorkHub_ER_Diagram.png)

### Tables & Relationships (`WorkHubDB`)
1. **`Plant`**: `PlantID` (PK), `PlantName`, `City`
2. **`Department`**: `DepartmentID` (PK), `DepartmentName`, `PlantID` (FK → `Plant`)
3. **`Employee`**: `EmployeeID` (PK), `FirstName`, `LastName`, `Email` (UNIQUE), `DepartmentID` (FK → `Department`), `ManagerID` (Self-FK → `Employee`), `HireDate`, `Salary` (`CHECK >= 0`)
4. **`LeaveRequest`**: `LeaveID` (PK), `EmployeeID` (FK → `Employee`), `LeaveType`, `StartDate`, `EndDate`, `Status` (`DEFAULT 'Pending'`)
5. **`Timesheet`**: `TimesheetID` (PK), `EmployeeID` (FK → `Employee`), `WorkDate`, `HoursWorked` (`CHECK >= 0`), `OvertimeHours` (`DEFAULT 0`)
6. **`PerformanceReview`**: `ReviewID` (PK), `EmployeeID` (FK → `Employee`), `ReviewerID` (FK → `Employee`), `ReviewDate`, `Rating` (`CHECK BETWEEN 1 AND 5`), `Comments`

---

## ⚙️ Key Features & Business Rules
* **Encapsulation & Inheritance:** `Manager` inherits from `Employee`; all entity attributes use `_private` backing fields with `@property` getters/setters enforcing domain validation.
* **Custom Exceptions (`exception/`):**
  * `InvalidLeaveRequestError` — Raised when `end_date < start_date` or leave overlaps approved dates.
  * `InsufficientLeaveBalanceError` — Raised when requested days exceed available leave balance.
  * `InvalidTimesheetError` — Raised when `hours_worked < 0` or `hours_worked > 24`.
  * `UnauthorizedApprovalError` — Raised when a non-manager attempts to approve a leave request.
  * `DuplicateReviewError` — Raised when an employee is reviewed twice in the same cycle.
  * `EmployeeNotFoundError` — Raised when querying a non-existent `employee_id`.
  * `CircularReportingError` — Raised when assigning a manager creates a reporting loop.
* **Analytics (`ReportGenerator`):** Generates headcount by department, employees on leave today, average overtime per department, top-rated employees, pending leave approvals, and salary distribution (min/max/avg).
* **Concurrency Scenarios:** Executes parallel monthly payroll calculation, bulk fiscal-year leave balance recalculation, review cycle reminder sweeps, and HR dashboard aggregation with before/after execution timestamps.

---

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone <your-github-repo-url>
cd WorkHub
```

### 2. Create a Virtual Environment & Install Dependencies
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Set Up the Database
1. Open MySQL Workbench (or SSMS) and execute `sql/schema.sql` to create `WorkHubDB` and all tables/constraints.
2. Execute `sql/seed_data.sql` to populate sample records.

### 4. Configure Database Credentials
Create a `config.ini` file in the project root directory (never commit real passwords to Git):
```ini
[database]
host = localhost
port = 3306
database = WorkHubDB
user = root
password = your_password_here
```

---

## ▶️ Running the Application & Tests

### Run the Console Application
From the root directory, run:
```bash
python -m main.main_module
```

### Run Unit Tests
Execute the test suite using `pytest` or `unittest`:
```bash
pytest -v
# or
python -m unittest discover -s tests
```

---

## ✅ Sprint Deliverables Checklist
- [x] **Sprint 1:** ER diagram (`docs/`), DDL scripts (`sql/schema.sql`), sample data (`sql/seed_data.sql`), constraint verification.
- [ ] **Sprint 2:** Entity classes with encapsulation, inheritance (`Manager` → `Employee`), and domain business rules.
- [ ] **Sprint 3:** 6 ABC service interfaces, 7 custom exceptions, `ReportGenerator`, and concurrency demos.
- [ ] **Sprint 4:** `PropertyUtil` & `DBConnection`, parameterized SQL DAO implementations, `MainModule` console menu, and unit tests (`TC01–TC10`).