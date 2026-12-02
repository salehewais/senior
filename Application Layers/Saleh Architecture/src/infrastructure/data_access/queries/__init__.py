from .base import UserQueries
from .mysql.user_queries import MySQLUserQueries
from .postgres.user_queries import PostgresUserQueries
from .sqlite.user_queries import SQLiteUserQueries


def get_user_queries(dialect: str) -> UserQueries:
    mapping = {
        "postgres": PostgresUserQueries,
        "mysql": MySQLUserQueries,
        "sqlite": SQLiteUserQueries,
    }
    try:
        return mapping[dialect]()
    except KeyError as exc:
        raise ValueError(f"unsupported dialect: {dialect}") from exc


__all__ = [
    "UserQueries",
    "PostgresUserQueries",
    "MySQLUserQueries",
    "SQLiteUserQueries",
    "get_user_queries",
]
