
from dao.performance_review_service import IPerformanceReviewService
from util.database_context import DatabaseContext
from exception.custom_exceptions import DuplicateReviewError


class PerformanceReviewDBService(IPerformanceReviewService):

    def get_performance_review_by_id(self, review_id):
        query = """
            SELECT ReviewID, EmployeeID, ReviewerID,
                   ReviewDate, Rating, Comments
            FROM PerformanceReview
            WHERE ReviewID=?
        """
        rows = DatabaseContext.fetch_all(query, (review_id,))
        if not rows:
            raise ValueError("Performance review not found.")
        return rows[0]

    def get_all_performance_reviews(self):
        return DatabaseContext.fetch_all(
            """
            SELECT ReviewID, EmployeeID, ReviewerID,
                   ReviewDate, Rating, Comments
            FROM PerformanceReview
            """
        )

    def add_performance_review(self, review_data):
        review_data.validate_rating()

        duplicate_query = """
            SELECT TOP 1 ReviewID
            FROM PerformanceReview
            WHERE EmployeeID=?
              AND YEAR(ReviewDate)=YEAR(GETDATE())
        """
        duplicate = DatabaseContext.fetch_one(
            duplicate_query, (review_data.employee,)
        )

        if duplicate:
            raise DuplicateReviewError(
                "This employee already has a review in the current cycle."
            )

        query = """
            INSERT INTO PerformanceReview
            (EmployeeID, ReviewerID, ReviewDate, Rating, Comments)
            OUTPUT INSERTED.ReviewID
            VALUES (?, ?, GETDATE(), ?, ?)
        """
        result = DatabaseContext.fetch_one(
            query,
            (
                review_data.employee,
                review_data.reviewer,
                review_data.rating,
                review_data.comments
            )
        )
        return result[0]

    def update_performance_review(self, review_data):
        review_data.validate_rating()

        duplicate_query = """
            SELECT TOP 1 ReviewID
            FROM PerformanceReview
            WHERE EmployeeID=?
              AND YEAR(ReviewDate) = (
                  SELECT YEAR(ReviewDate)
                  FROM PerformanceReview
                  WHERE ReviewID=?
              )
              AND ReviewID<>?
        """
        duplicate = DatabaseContext.fetch_one(
            duplicate_query,
            (
                review_data.employee,
                review_data.review_id,
                review_data.review_id
            )
        )

        if duplicate:
            raise DuplicateReviewError(
                "This employee already has another review in this cycle."
            )

        query = """
            UPDATE PerformanceReview
            SET EmployeeID=?, ReviewerID=?, Rating=?, Comments=?
            WHERE ReviewID=?
        """
        result = DatabaseContext.execute_query(
            query,
            (
                review_data.employee,
                review_data.reviewer,
                review_data.rating,
                review_data.comments,
                review_data.review_id
            )
        )

        if result == 0:
            raise ValueError("Performance review not found.")

        return True

    def delete_performance_review(self, review_id):
        self.get_performance_review_by_id(review_id)
        DatabaseContext.execute_query(
            "DELETE FROM PerformanceReview WHERE ReviewID=?",
            (review_id,)
        )
        return True
