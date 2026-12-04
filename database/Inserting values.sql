USE WorkHubDB;

INSERT INTO Plant(PlantName, City)
VALUES
('Chennai Plant', 'Chennai'),
('Bangalore Plant', 'Bangalore'),
('Hyderabad Plant', 'Hyderabad'),
('Mumbai Plant', 'Mumbai');

INSERT INTO Department(DepartmentName, PlantID)
VALUES
('Human Resources', 1),
('Information Technology', 1),
('Finance', 2),
('Operations', 3),
('Marketing', 4);

ALTER TABLE Employee
ALTER COLUMN ManagerID INT NULL;

INSERT INTO Employee
(FirstName, LastName, Email, DepartmentID, ManagerID, HireDate, Salary)
VALUES
('Arun', 'Kumar', 'arun@workhub.com', 1, NULL, '2024-01-15', 75000);

INSERT INTO Employee
(FirstName, LastName, Email, DepartmentID, ManagerID, HireDate, Salary)
VALUES
('Priya', 'Sharma', 'priya@workhub.com', 1, 1, '2024-03-10', 55000),
('Rahul', 'Verma', 'rahul@workhub.com', 2, 1, '2024-04-15', 60000),
('Sneha', 'Reddy', 'sneha@workhub.com', 3, 1, '2024-05-20', 50000),
('Karthik', 'Rao', 'karthik@workhub.com', 4, 1, '2024-06-01', 48000);

INSERT INTO LeaveRequest
(EmployeeID, LeaveType, StartDate, EndDate, Status)
VALUES
(2, 'Casual', '2026-12-10', '2026-12-11', 'Pending'),
(3, 'Sick', '2026-12-05', '2026-12-06', 'Approved'),
(4, 'Annual', '2026-12-15', '2026-12-19', 'Pending'),
(5, 'Casual', '2026-12-20', '2026-12-20', 'Rejected');

INSERT INTO Timesheet
(EmployeeID, WorkDate, HoursWorked, OvertimeHours)
VALUES
(2, '2026-12-01', 8.00, 1.50),
(2, '2026-12-02', 8.00, 0.00),
(3, '2026-12-01', 7.50, 0.50),
(3, '2026-12-02', 8.00, 1.00),
(4, '2026-12-01', 8.00, 0.00),
(5, '2026-12-01', 9.00, 1.00);

INSERT INTO PerformanceReview
(EmployeeID, ReviewerID, ReviewDate, Rating, Comments)
VALUES
(2, 1, '2026-11-15', 5, 'Excellent performance and teamwork'),
(3, 1, '2026-11-16', 4, 'Good technical skills'),
(4, 1, '2026-11-17', 3, 'Meets performance expectations'),
(5, 1, '2026-11-18', 4, 'Consistent and reliable performance');

