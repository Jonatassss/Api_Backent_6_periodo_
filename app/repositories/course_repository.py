from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities.models import Course


class CourseRepository:
    def __init__(self, db: Session) -> None:
        self._db = db

    def list_courses(self) -> Sequence[Course]:
        stmt = select(Course)
        return self._db.execute(stmt).scalars().all()

    def get_by_id(self, course_id: int) -> Course | None:
        return self._db.get(Course, course_id)

    def create(self, course: Course) -> Course:
        self._db.add(course)
        self._db.commit()
        self._db.refresh(course)
        return course

    def delete(self, course: Course) -> None:
        self._db.delete(course)
        self._db.commit()

    def save(self, course: Course) -> Course:
        self._db.add(course)
        self._db.commit()
        self._db.refresh(course)
        return course

