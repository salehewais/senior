"""MySQL SQL for the users table (%(param)s placeholders via PyMySQL)."""

from __future__ import annotations

from src.infrastructure.data_access.queries.base import UserQueries


class MySQLUserQueries(UserQueries):
    def create_table(self) -> str:
        return """
        CREATE TABLE IF NOT EXISTS users (
            id CHAR(36) PRIMARY KEY,
            email VARCHAR(255) NOT NULL UNIQUE,
            name VARCHAR(120) NOT NULL,
            created_at DATETIME(6) NOT NULL
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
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
