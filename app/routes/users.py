from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.responses import create_response
from app.schemas import StandardResponse, UserCreate, UserRead, UserUpdate
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)


@router.post(
    "",
    response_model=StandardResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(payload: UserCreate, service: UserService = Depends(get_user_service)) -> dict:
    user = service.create_user(payload)
    return create_response(True, "User created", user.model_dump())


@router.get(
    "",
    response_model=StandardResponse,
)
def list_users(service: UserService = Depends(get_user_service)) -> dict:
    users = service.list_users()
    data = [user.model_dump() for user in users]
    return create_response(True, None, data)


@router.get(
    "/{user_id}",
    response_model=StandardResponse,
)
def get_user(user_id: int, service: UserService = Depends(get_user_service)) -> dict:
    user = service.get_user(user_id)
    return create_response(True, None, user.model_dump())


@router.put(
    "/{user_id}",
    response_model=StandardResponse,
)
def update_user(
    user_id: int,
    payload: UserUpdate,
    service: UserService = Depends(get_user_service),
) -> dict:
    user = service.update_user(user_id, payload)
    return create_response(True, "User updated", user.model_dump())


@router.delete(
    "/{user_id}",
    response_model=StandardResponse,
)
def delete_user(
    user_id: int,
    service: UserService = Depends(get_user_service),
) -> dict:
    service.delete_user(user_id)
    return create_response(True, "User deleted", None)

