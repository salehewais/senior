"""Dialect-agnostic query contract for the users table."""

from __future__ import annotations

from abc import ABC, abstractmethod


class UserQueries(ABC):
    @abstractmethod
    def create_table(self) -> str:
        """DDL that creates the users table if missing."""

    @abstractmethod
    def insert_user(self) -> str:
        """INSERT returning/storing a user row."""

    @abstractmethod
    def select_by_email(self) -> str:
        """SELECT one user by email."""

    @abstractmethod
    def select_by_id(self) -> str:
        """SELECT one user by id."""
