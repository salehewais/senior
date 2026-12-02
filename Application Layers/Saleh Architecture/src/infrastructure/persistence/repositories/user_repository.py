"""Infrastructure adapter implementing IUserRepository."""

from __future__ import annotations

from typing import Optional

from src.application.interfaces.user_repository import IUserRepository
from src.domain.entities.user import User
from src.infrastructure.data_access.data_sources.base import DataSource
from src.infrastructure.data_access.models.user_model import UserModel
from src.infrastructure.data_access.queries import UserQueries, get_user_queries
from src.infrastructure.persistence.mappers.user_mapper import UserMapper


class UserRepository(IUserRepository):
    def __init__(
        self,
        data_source: DataSource,
        queries: UserQueries | None = None,
    ) -> None:
        self._db = data_source
        self._queries = queries or get_user_queries(data_source.dialect)
        self._db.ensure_schema(self._queries.create_table())

    def save(self, user: User) -> User:
        model = UserMapper.to_model(user)
        params = model.to_params()
        # SQLite stores timestamps as ISO strings
        if self._db.dialect == "sqlite" and hasattr(params["created_at"], "isoformat"):
            params["created_at"] = params["created_at"].isoformat()

        self._db.execute(self._queries.insert_user(), params)
        return user

    def find_by_email(self, email: str) -> Optional[User]:
        row = self._db.fetch_one(
            self._queries.select_by_email(),
            {"email": email.strip().lower()},
        )
        if row is None:
            return None
        return UserMapper.to_entity(UserModel.from_row(row))

    def find_by_id(self, user_id: str) -> Optional[User]:
        row = self._db.fetch_one(
            self._queries.select_by_id(),
            {"id": user_id},
        )
        if row is None:
            return None
        return UserMapper.to_entity(UserModel.from_row(row))
