from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities.models import Course, Enrollment


class EnrollmentRepository:
    def __init__(self, db: Session) -> None:
        self._db = db

    def create(self, enrollment: Enrollment) -> Enrollment:
        self._db.add(enrollment)
        self._db.commit()
        self._db.refresh(enrollment)
        return enrollment

    def exists_by_user_and_course(self, user_id: int, course_id: int) -> bool:
        stmt = select(Enrollment).where(
            Enrollment.user_id == user_id,
            Enrollment.course_id == course_id,
        )
        return self._db.execute(stmt).scalar_one_or_none() is not None

    def get_courses_by_user(self, user_id: int) -> Sequence[Course]:
        stmt = (
            select(Course)
            .join(Enrollment, Enrollment.course_id == Course.id)
            .where(Enrollment.user_id == user_id)
        )
        return self._db.execute(stmt).scalars().all()

