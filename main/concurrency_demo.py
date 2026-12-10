
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import time


def calculate_payroll(employee):
    time.sleep(0.1)
    return {
        "employee_id": employee["id"],
        "net_pay": employee["salary"] - employee["deductions"]
    }


def recalculate_leave_balance(employee):
    return {
        "employee_id": employee["id"],
        "leave_balance": employee["leave_balance"] + 1
    }


def send_review_reminder(employee):
    return f"Reminder queued for {employee['name']}"


def load_dashboard_data():
    return {
        "headcount": 100,
        "pending_leave": 12,
        "review_completion": 85,
        "payroll_status": "Completed"
    }


def run_concurrency_demo():

    employees = [
        {"id": 1, "salary": 30000, "deductions": 2000,
         "leave_balance": 10, "name": "Arun"},
        {"id": 2, "salary": 40000, "deductions": 3000,
         "leave_balance": 8, "name": "Priya"},
        {"id": 3, "salary": 35000, "deductions": 2500,
         "leave_balance": 12, "name": "Rahul"}
    ]

    print("\n1. PARALLEL MONTHLY PAYROLL")

    start = datetime.now()
    print("Before:", start)

    with ThreadPoolExecutor(max_workers=3) as executor:
        payroll = list(executor.map(calculate_payroll, employees))

    print("Payroll:", payroll)
    print("After:", datetime.now())

    print("\n2. BULK LEAVE BALANCE RECALCULATION")

    with ThreadPoolExecutor(max_workers=3) as executor:
        balances = list(
            executor.map(recalculate_leave_balance, employees)
        )

    print(balances)

    print("\n3. REVIEW CYCLE REMINDER SWEEP")

    with ThreadPoolExecutor(max_workers=3) as executor:
        reminders = list(
            executor.map(send_review_reminder, employees)
        )

    print(reminders)

    print("\n4. HR DASHBOARD LOAD")

    with ThreadPoolExecutor(max_workers=4) as executor:
        dashboard = list(
            executor.map(
                lambda function: function(),
                [
                    lambda: "Headcount: 100",
                    lambda: "Pending leave: 12",
                    lambda: "Review completion: 85%",
                    lambda: "Payroll: Completed"
                ]
            )
        )

    print(dashboard)


if __name__ == "__main__":
    run_concurrency_demo()
