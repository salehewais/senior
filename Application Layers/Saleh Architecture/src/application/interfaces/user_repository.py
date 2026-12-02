"""Application port: persistence contract owned by the application layer."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from src.domain.entities.user import User


class IUserRepository(ABC):
    @abstractmethod
    def save(self, user: User) -> User:
        """Persist a new user and return the stored entity."""

    @abstractmethod
    def find_by_email(self, email: str) -> Optional[User]:
        """Return the user with the given email, or None."""

    @abstractmethod
    def find_by_id(self, user_id: str) -> Optional[User]:
        """Return the user with the given id, or None."""
