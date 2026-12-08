
from abc import ABC, abstractmethod


class DepartmentService(ABC):

    @abstractmethod
    def add_department(self, department):
        pass

    @abstractmethod
    def get_department_by_id(self, department_id):
        pass

    @abstractmethod
    def update_department(self, department):
        pass

    @abstractmethod
    def delete_department(self, department_id):
        pass

    @abstractmethod
    def get_all_departments(self):
        pass
