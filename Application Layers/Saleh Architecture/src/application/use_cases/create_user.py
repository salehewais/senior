"""Application use case: create a user through the repository port."""

from __future__ import annotations

from dataclasses import dataclass

from src.application.interfaces.user_repository import IUserRepository
from src.domain.entities.user import User


class EmailAlreadyExistsError(Exception):
    """Raised when a user with the same email already exists."""


@dataclass(frozen=True)
class CreateUserInput:
    email: str
    name: str


@dataclass(frozen=True)
class CreateUserOutput:
    id: str
    email: str
    name: str
    created_at: str


class CreateUser:
    def __init__(self, user_repository: IUserRepository) -> None:
        self._users = user_repository

    def execute(self, data: CreateUserInput) -> CreateUserOutput:
        existing = self._users.find_by_email(data.email)
        if existing is not None:
            raise EmailAlreadyExistsError(
                f"user with email '{data.email}' already exists"
            )

        user = User(email=data.email, name=data.name)
        saved = self._users.save(user)

        return CreateUserOutput(
            id=saved.id,
            email=saved.email,
            name=saved.name,
            created_at=saved.created_at.isoformat(),
        )
