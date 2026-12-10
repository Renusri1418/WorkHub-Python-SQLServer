
import unittest

from dao.performance_review_service_impl import PerformanceReviewService
from entity.employee import Employee
from entity.performance_review import PerformanceReview
from exception.custom_exceptions import DuplicateReviewError


class TestPerformanceReviewService(unittest.TestCase):

    def setUp(self):
        self.service = PerformanceReviewService()
        self.employee = Employee(1, "Arun", "Kumar")
        self.manager = Employee(2, "Priya", "Sharma")

    def test_valid_review(self):
        review = PerformanceReview(
            1, self.employee, self.manager, 4, "Good work"
        )
        self.service.submit_review(review, "2026")
        self.assertEqual(len(self.service.get_all_performance_reviews()), 1)

    def test_duplicate_review(self):
        review1 = PerformanceReview(
            1, self.employee, self.manager, 4, "Good"
        )
        review2 = PerformanceReview(
            2, self.employee, self.manager, 5, "Excellent"
        )

        self.service.submit_review(review1, "2026")

        with self.assertRaises(DuplicateReviewError):
            self.service.submit_review(review2, "2026")

    def test_different_review_cycles(self):
        review1 = PerformanceReview(
            1, self.employee, self.manager, 4, "Good"
        )
        review2 = PerformanceReview(
            2, self.employee, self.manager, 5, "Excellent"
        )

        self.service.submit_review(review1, "2026")
        self.service.submit_review(review2, "2027")

        self.assertEqual(len(self.service.get_all_performance_reviews()), 2)

    def test_get_review(self):
        review = PerformanceReview(
            1, self.employee, self.manager, 4, "Good"
        )
        self.service.submit_review(review, "2026")
        self.assertEqual(
            self.service.get_performance_review_by_id(1), review
        )

    def test_delete_review(self):
        review = PerformanceReview(
            1, self.employee, self.manager, 4, "Good"
        )
        self.service.submit_review(review, "2026")
        self.service.delete_performance_review(1)
        self.assertEqual(len(self.service.get_all_performance_reviews()), 0)


if __name__ == "__main__":
    unittest.main()
