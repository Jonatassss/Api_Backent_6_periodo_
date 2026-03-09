from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.entities.models import Enrollment
from app.repositories.course_repository import CourseRepository
from app.repositories.enrollment_repository import EnrollmentRepository
from app.repositories.user_repository import UserRepository
from app.schemas import CourseRead, EnrollmentCreate, EnrollmentRead, UserRead, UserWithCourses


class EnrollmentService:
    def __init__(self, db: Session) -> None:
        self._db = db
        self._enroll_repo = EnrollmentRepository(db)
        self._user_repo = UserRepository(db)
        self._course_repo = CourseRepository(db)

    def create_enrollment(self, data: EnrollmentCreate) -> EnrollmentRead:
        user = self._user_repo.get_by_id(data.user_id)
        if user is None:
            raise NotFoundError("User not found")

        course = self._course_repo.get_by_id(data.course_id)
        if course is None:
            raise NotFoundError("Course not found")

        if self._enroll_repo.exists_by_user_and_course(data.user_id, data.course_id):
            raise ConflictError("User already enrolled in this course")

        enrollment = Enrollment(user_id=data.user_id, course_id=data.course_id)
        created = self._enroll_repo.create(enrollment)
        return EnrollmentRead.model_validate(created)

    def get_user_courses(self, user_id: int) -> UserWithCourses:
        user = self._user_repo.get_by_id(user_id)
        if user is None:
            raise NotFoundError("User not found")

        courses = self._enroll_repo.get_courses_by_user(user_id)
        courses_read = [CourseRead.model_validate(course) for course in courses]

        return UserWithCourses(
            user=UserRead.model_validate(user),
            courses=courses_read,
        )

