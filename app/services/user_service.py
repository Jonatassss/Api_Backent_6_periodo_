from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.entities.models import User
from app.repositories.user_repository import UserRepository
from app.schemas import UserCreate, UserRead, UserUpdate


class UserService:
    def __init__(self, db: Session) -> None:
        self._repo = UserRepository(db)

    def list_users(self) -> list[UserRead]:
        users = self._repo.list_users()
        return [UserRead.model_validate(user) for user in users]

    def get_user(self, user_id: int) -> UserRead:
        user = self._repo.get_by_id(user_id)
        if user is None:
            raise NotFoundError("User not found")
        return UserRead.model_validate(user)

    def create_user(self, data: UserCreate) -> UserRead:
        existing = self._repo.get_by_email(data.email)
        if existing is not None:
            raise ConflictError("Email already in use")

        user = User(name=data.name, email=data.email)
        created = self._repo.create(user)
        return UserRead.model_validate(created)

    def update_user(self, user_id: int, data: UserUpdate) -> UserRead:
        user = self._repo.get_by_id(user_id)
        if user is None:
            raise NotFoundError("User not found")

        if data.name is not None:
            user.name = data.name

        updated = self._repo.save(user)
        return UserRead.model_validate(updated)

    def delete_user(self, user_id: int) -> None:
        user = self._repo.get_by_id(user_id)
        if user is None:
            raise NotFoundError("User not found")
        self._repo.delete(user)

