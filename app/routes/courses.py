from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.responses import create_response
from app.schemas import CourseCreate, CourseRead, CourseUpdate, StandardResponse
from app.services.course_service import CourseService

router = APIRouter(prefix="/courses", tags=["courses"])


def get_course_service(db: Session = Depends(get_db)) -> CourseService:
    return CourseService(db)


@router.post(
    "",
    response_model=StandardResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_course(
    payload: CourseCreate,
    service: CourseService = Depends(get_course_service),
) -> dict:
    course = service.create_course(payload)
    return create_response(True, "Course created", course.model_dump())


@router.get(
    "",
    response_model=StandardResponse,
)
def list_courses(service: CourseService = Depends(get_course_service)) -> dict:
    courses = service.list_courses()
    data = [course.model_dump() for course in courses]
    return create_response(True, None, data)


@router.get(
    "/{course_id}",
    response_model=StandardResponse,
)
def get_course(
    course_id: int,
    service: CourseService = Depends(get_course_service),
) -> dict:
    course = service.get_course(course_id)
    return create_response(True, None, course.model_dump())


@router.put(
    "/{course_id}",
    response_model=StandardResponse,
)
def update_course(
    course_id: int,
    payload: CourseUpdate,
    service: CourseService = Depends(get_course_service),
) -> dict:
    course = service.update_course(course_id, payload)
    return create_response(True, "Course updated", course.model_dump())


@router.delete(
    "/{course_id}",
    response_model=StandardResponse,
)
def delete_course(
    course_id: int,
    service: CourseService = Depends(get_course_service),
) -> dict:
    service.delete_course(course_id)
    return create_response(True, "Course deleted", None)

