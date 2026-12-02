"""Composition root: wires layers without leaking infrastructure upward."""

from __future__ import annotations

import os

from src.application.use_cases.create_user import CreateUser
from src.infrastructure.data_access.data_sources import (
    DataSource,
    MySQLConfig,
    MySQLDataSource,
    PostgresConfig,
    PostgresDataSource,
    SQLiteConfig,
    SQLiteDataSource,
)
from src.infrastructure.persistence.repositories.user_repository import (
    UserRepository,
)
from src.presentation.api.user_controller import create_app


def build_data_source(driver: str | None = None) -> DataSource:
    dialect = (driver or os.getenv("DB_DRIVER", "sqlite")).lower()

    if dialect in ("postgres", "postgresql"):
        return PostgresDataSource(PostgresConfig.from_env())
    if dialect == "mysql":
        return MySQLDataSource(MySQLConfig.from_env())
    if dialect == "sqlite":
        return SQLiteDataSource(SQLiteConfig.from_env())

    raise ValueError(
        f"unsupported DB_DRIVER '{dialect}'. use sqlite | postgres | mysql"
    )


def build_create_user(driver: str | None = None) -> CreateUser:
    data_source = build_data_source(driver)
    repository = UserRepository(data_source)
    return CreateUser(repository)


def build_app(driver: str | None = None):
    return create_app(create_user_use_case=build_create_user(driver))
