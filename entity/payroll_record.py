
class PayrollRecord:

    def __init__(
        self,
        payroll_id=None,
        employee=None,
        gross_pay=0,
        deductions=0,
        net_pay=0
    ):
        self.__payroll_id = payroll_id
        self.__employee = employee
        self.__gross_pay = gross_pay
        self.__deductions = deductions
        self.__net_pay = net_pay

        self.calculate_net_pay()

    @property
    def payroll_id(self):
        return self.__payroll_id

    @property
    def employee(self):
        return self.__employee

    @property
    def gross_pay(self):
        return self.__gross_pay

    @gross_pay.setter
    def gross_pay(self, value):
        if value < 0:
            raise ValueError("Gross pay cannot be negative.")
        self.__gross_pay = value
        self.calculate_net_pay()

    @property
    def deductions(self):
        return self.__deductions

    @deductions.setter
    def deductions(self, value):
        if value < 0:
            raise ValueError("Deductions cannot be negative.")
        self.__deductions = value
        self.calculate_net_pay()

    @property
    def net_pay(self):
        return self.__net_pay

    def calculate_net_pay(self):
        if self.__gross_pay < 0 or self.__deductions < 0:
            raise ValueError("Pay values cannot be negative.")

        if self.__deductions > self.__gross_pay:
            raise ValueError("Deductions cannot exceed gross pay.")

        self.__net_pay = self.__gross_pay - self.__deductions
        return self.__net_pay
