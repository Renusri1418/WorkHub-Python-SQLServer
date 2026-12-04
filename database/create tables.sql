USE WorkHubDB;
GO

CREATE TABLE Plant(
	PlantID INT IDENTITY(1,1) PRIMARY KEY,
	PlantName VARCHAR(100) NOT NULL,
	City VARCHAR(50) NOT NULL
);

CREATE TABLE Department(
	DepartmentID INT IDENTITY(1,1) PRIMARY KEY,
	DepartmentName VARCHAR(100) NOT NULL,
	PlantID INT NOT NULL,

	CONSTRAINT FK_Department_Plant
	FOREIGN KEY(PlantID)
	REFERENCES Plant(PlantID)
);

CREATE TABLE Employee(
	EmployeeID INT IDENTITY(1,1) PRIMARY KEY,
	FirstName VARCHAR(50) NOT NULL,
	LastName VARCHAR(50) NOT NULL,
	Email VARCHAR(100) NOT NULL UNIQUE,
	DepartmentID INT NOT NULL,
	ManagerID INT NOT NULL,
	HireDate DATE NOT NULL,
	Salary DECIMAL(12,2) NOT NULL,

	CONSTRAINT FK_Employee_Department
	FOREIGN KEY(DepartmentID)
	REFERENCES Department(DepartmentID),
	
	CONSTRAINT FK_Employee_Manager
    FOREIGN KEY (ManagerID)
    REFERENCES Employee(EmployeeID),

    CONSTRAINT CHK_Employee_Salary
        CHECK (Salary >= 0),

    CONSTRAINT CHK_Employee_Manager
        CHECK (ManagerID <> EmployeeID)
);

CREATE TABLE LeaveRequest(
	LeaveID INT IDENTITY(1,1) PRIMARY KEY,
	EmployeeID INT NOT NULL,
	LeaveType VARCHAR(50) NOT NULL,
	StartDate DATE NOT NULL,
	EndDate DATE NOT NULL,
	Status VARCHAR(20) NOT NULL DEFAULT 'Pending',

	CONSTRAINT FK_LeaveRequest_Employee
	FOREIGN KEY (EmployeeID)
	REFERENCES Employee(EmployeeID),

	CONSTRAINT CHK_LeaveRequest_Dates
	CHECK (EndDate>=StartDate),

	CONSTRAINT CHK_LeaveRequest_Status
	CHECK (Status IN ('Pending', 'Approved', 'Rejected'))
);

CREATE TABLE TimeSheet(
	TimeSheetID INT IDENTITY(1,1) PRIMARY KEY,
	EmployeeID INT NOT NULL,
	WorkDate DATE NOT NULL,
	HoursWorked DECIMAL(5,2) NOT NULL,
	OvertimeHours DECIMAL(5,2) NOT NULL DEFAULT 0,

	CONSTRAINT FK_Timesheet_Employee
        FOREIGN KEY (EmployeeID)
        REFERENCES Employee(EmployeeID),

    CONSTRAINT CHK_Timesheet_HoursWorked
        CHECK (HoursWorked >= 0 AND HoursWorked <= 24),

    CONSTRAINT CHK_Timesheet_Overtime
        CHECK (OvertimeHours >= 0 AND OvertimeHours <= 24)
);

CREATE TABLE PerformanceReview (
    ReviewID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT NOT NULL,
    ReviewerID INT NOT NULL,
    ReviewDate DATE NOT NULL,
    Rating INT NOT NULL,
    Comments VARCHAR(500),

    CONSTRAINT FK_PerformanceReview_Employee
        FOREIGN KEY (EmployeeID)
        REFERENCES Employee(EmployeeID),

    CONSTRAINT FK_PerformanceReview_Reviewer
        FOREIGN KEY (ReviewerID)
        REFERENCES Employee(EmployeeID),

    CONSTRAINT CHK_PerformanceReview_Rating
        CHECK (Rating BETWEEN 1 AND 5)
);