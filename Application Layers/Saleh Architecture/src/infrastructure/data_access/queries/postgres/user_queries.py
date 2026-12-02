"""PostgreSQL SQL for the users table (named %(param)s placeholders)."""

from __future__ import annotations

from src.infrastructure.data_access.queries.base import UserQueries


class PostgresUserQueries(UserQueries):
    def create_table(self) -> str:
        return """
        CREATE TABLE IF NOT EXISTS users (
            id UUID PRIMARY KEY,
            email TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            created_at TIMESTAMPTZ NOT NULL
        )
        """

    def insert_user(self) -> str:
        return """
        INSERT INTO users (id, email, name, created_at)
        VALUES (%(id)s, %(email)s, %(name)s, %(created_at)s)
        """

    def select_by_email(self) -> str:
        return """
        SELECT id, email, name, created_at
        FROM users
        WHERE email = %(email)s
        """

    def select_by_id(self) -> str:
        return """
        SELECT id, email, name, created_at
        FROM users
        WHERE id = %(id)s
        """
