"""SQLite SQL for the users table (:param placeholders)."""

from __future__ import annotations

from src.infrastructure.data_access.queries.base import UserQueries


class SQLiteUserQueries(UserQueries):
    def create_table(self) -> str:
        return """
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            email TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """

    def insert_user(self) -> str:
        return """
        INSERT INTO users (id, email, name, created_at)
        VALUES (:id, :email, :name, :created_at)
        """

    def select_by_email(self) -> str:
        return """
        SELECT id, email, name, created_at
        FROM users
        WHERE email = :email
        """

    def select_by_id(self) -> str:
        return """
        SELECT id, email, name, created_at
        FROM users
        WHERE id = :id
        """
