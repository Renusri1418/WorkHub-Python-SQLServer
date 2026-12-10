from exception.custom_exceptions import InvalidRatingError


class PerformanceReview:

    def __init__(
        self,
        review_id=None,
        employee=None,
        reviewer=None,
        rating=1,
        comments=""
    ):
        self.__review_id = review_id
        self.__employee = employee
        self.__reviewer = reviewer
        self.__rating = rating
        self.__comments = comments

        self.validate_rating()

    @property
    def review_id(self):
        return self.__review_id

    @property
    def employee(self):
        return self.__employee

    @property
    def reviewer(self):
        return self.__reviewer

    @property
    def rating(self):
        return self.__rating

    @rating.setter
    def rating(self, value):
        if not isinstance(value, int) or not 1 <= value <= 5:
            raise InvalidRatingError("Rating must be between 1 and 5.")
        self.__rating = value

    @property
    def comments(self):
        return self.__comments

    @comments.setter
    def comments(self, value):
        self.__comments = value

    def validate_rating(self):
        if not isinstance(self.__rating, int) or not 1 <= self.__rating <= 5:
            raise InvalidRatingError("Rating must be between 1 and 5.")
        return True

    def submit(self):
        self.validate_rating()
        return True
