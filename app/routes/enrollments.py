from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.responses import create_response
from app.schemas import EnrollmentCreate, StandardResponse
from app.services.enrollment_service import EnrollmentService

router = APIRouter(prefix="/enrollments", tags=["enrollments"])


def get_enrollment_service(db: Session = Depends(get_db)) -> EnrollmentService:
    return EnrollmentService(db)


@router.post(
    "",
    response_model=StandardResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_enrollment(
    payload: EnrollmentCreate,
    service: EnrollmentService = Depends(get_enrollment_service),
) -> dict:
    enrollment = service.create_enrollment(payload)
    return create_response(True, "Enrollment created", enrollment.model_dump())

