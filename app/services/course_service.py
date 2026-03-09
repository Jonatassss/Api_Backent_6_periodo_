from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.entities.models import Course
from app.repositories.course_repository import CourseRepository
from app.schemas import CourseCreate, CourseRead, CourseUpdate


class CourseService:
    def __init__(self, db: Session) -> None:
        self._repo = CourseRepository(db)

    def list_courses(self) -> list[CourseRead]:
        courses = self._repo.list_courses()
        return [CourseRead.model_validate(course) for course in courses]

    def get_course(self, course_id: int) -> CourseRead:
        course = self._repo.get_by_id(course_id)
        if course is None:
            raise NotFoundError("Course not found")
        return CourseRead.model_validate(course)

    def create_course(self, data: CourseCreate) -> CourseRead:
        course = Course(
            title=data.title,
            description=data.description,
            workload=data.workload,
        )
        created = self._repo.create(course)
        return CourseRead.model_validate(created)

    def update_course(self, course_id: int, data: CourseUpdate) -> CourseRead:
        course = self._repo.get_by_id(course_id)
        if course is None:
            raise NotFoundError("Course not found")

        if data.title is not None:
            course.title = data.title
        if data.description is not None:
            course.description = data.description
        if data.workload is not None:
            course.workload = data.workload

        updated = self._repo.save(course)
        return CourseRead.model_validate(updated)

    def delete_course(self, course_id: int) -> None:
        course = self._repo.get_by_id(course_id)
        if course is None:
            raise NotFoundError("Course not found")
        self._repo.delete(course)

