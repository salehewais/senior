"""SQLite data source (stdlib sqlite3)."""

from __future__ import annotations

import sqlite3
from typing import Any

from src.infrastructure.data_access.data_sources.base import DataSource
from src.infrastructure.data_access.data_sources.sqlite.config import SQLiteConfig


class SQLiteDataSource(DataSource):
    dialect = "sqlite"

    def __init__(self, config: SQLiteConfig | None = None) -> None:
        self.config = config or SQLiteConfig.from_env()

    def connect(self) -> Any:
        self.config.ensure_parent()
        connection = sqlite3.connect(self.config.path)
        connection.row_factory = sqlite3.Row
        return connection
