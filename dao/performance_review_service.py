
from abc import ABC, abstractmethod


class PerformanceReviewService(ABC):

    @abstractmethod
    def add_review(self, review):
        pass

    @abstractmethod
    def get_review_by_id(self, review_id):
        pass

    @abstractmethod
    def update_review(self, review):
        pass

    @abstractmethod
    def delete_review(self, review_id):
        pass

    @abstractmethod
    def get_employee_reviews(self, employee_id):
        pass
