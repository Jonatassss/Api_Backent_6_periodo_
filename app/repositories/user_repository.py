from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.entities.models import User


class UserRepository:
    def __init__(self, db: Session) -> None:
        self._db = db

    def list_users(self) -> Sequence[User]:
        stmt = select(User)
        return self._db.execute(stmt).scalars().all()

    def get_by_id(self, user_id: int) -> User | None:
        return self._db.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return self._db.execute(stmt).scalar_one_or_none()

    def create(self, user: User) -> User:
        self._db.add(user)
        self._db.commit()
        self._db.refresh(user)
        return user

    def delete(self, user: User) -> None:
        self._db.delete(user)
        self._db.commit()

    def save(self, user: User) -> User:
        self._db.add(user)
        self._db.commit()
        self._db.refresh(user)
        return user

