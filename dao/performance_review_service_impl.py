
from dao.performance_review_service import IPerformanceReviewService
from exception.custom_exceptions import DuplicateReviewError


class PerformanceReviewService(IPerformanceReviewService):

    def __init__(self):
        self._reviews = {}
        self._review_cycles = {}

    def get_performance_review_by_id(self, review_id):
        if review_id not in self._reviews:
            raise ValueError(f"Review {review_id} not found.")
        return self._reviews[review_id]

    def get_all_performance_reviews(self):
        return list(self._reviews.values())

    def add_performance_review(self, review_data):
        review_id = review_data.review_id
        if review_id is None or review_id in self._reviews:
            raise ValueError("Invalid or duplicate review ID.")
        self._reviews[review_id] = review_data
        return review_data

    def update_performance_review(self, review_data):
        review_id = review_data.review_id
        if review_id not in self._reviews:
            raise ValueError("Review not found.")
        self._reviews[review_id] = review_data
        return review_data

    def delete_performance_review(self, review_id):
        review = self.get_performance_review_by_id(review_id)
        del self._reviews[review_id]
        self._review_cycles.pop(review_id, None)
        return review

    def submit_review(self, review_data, review_cycle):
        try:
            review_data.validate_rating()
        except (ValueError, TypeError) as error:
            raise ValueError(str(error)) from error

        employee_id = review_data.employee.get_employee_id()
        key = (employee_id, review_cycle)

        if key in self._review_cycles:
            raise DuplicateReviewError(
                "Employee already has a review in this cycle."
            )

        self.add_performance_review(review_data)
        self._review_cycles[key] = review_data.review_id
        return review_data
