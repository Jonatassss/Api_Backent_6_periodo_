from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.responses import create_response
from app.schemas import StandardResponse
from app.services.enrollment_service import EnrollmentService

router = APIRouter(prefix="/users", tags=["relations"])


def get_enrollment_service(db: Session = Depends(get_db)) -> EnrollmentService:
    return EnrollmentService(db)


@router.get(
    "/{user_id}/courses",
    response_model=StandardResponse,
)
def get_user_courses(
    user_id: int,
    service: EnrollmentService = Depends(get_enrollment_service),
) -> dict:
    user_with_courses = service.get_user_courses(user_id)
    return create_response(True, None, user_with_courses.model_dump())

