"""Maps between domain User and persistence UserModel."""

from __future__ import annotations

from datetime import datetime, timezone

from src.domain.entities.user import User
from src.infrastructure.data_access.models.user_model import UserModel


class UserMapper:
    @staticmethod
    def to_model(entity: User) -> UserModel:
        return UserModel(
            id=entity.id,
            email=entity.email,
            name=entity.name,
            created_at=entity.created_at,
        )

    @staticmethod
    def to_entity(model: UserModel) -> User:
        created_at = model.created_at
        if isinstance(created_at, str):
            created_at = datetime.fromisoformat(created_at)
            if created_at.tzinfo is None:
                created_at = created_at.replace(tzinfo=timezone.utc)

        return User(
            id=model.id,
            email=model.email,
            name=model.name,
            created_at=created_at,
        )
