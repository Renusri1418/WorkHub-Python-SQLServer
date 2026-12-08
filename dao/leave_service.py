
from abc import ABC, abstractmethod


class LeaveService(ABC):

    @abstractmethod
    def apply_leave(self, leave_request):
        pass

    @abstractmethod
    def get_leave_by_id(self, leave_id):
        pass

    @abstractmethod
    def approve_leave(self, leave_id):
        pass

    @abstractmethod
    def reject_leave(self, leave_id):
        pass

    @abstractmethod
    def get_employee_leaves(self, employee_id):
        pass
