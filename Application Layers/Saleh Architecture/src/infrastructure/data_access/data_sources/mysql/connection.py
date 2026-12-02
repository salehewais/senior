"""MySQL data source (PyMySQL)."""

from __future__ import annotations

from typing import Any

from src.infrastructure.data_access.data_sources.base import DataSource
from src.infrastructure.data_access.data_sources.mysql.config import MySQLConfig


class MySQLDataSource(DataSource):
    dialect = "mysql"

    def __init__(self, config: MySQLConfig | None = None) -> None:
        self.config = config or MySQLConfig.from_env()

    def connect(self) -> Any:
        try:
            import pymysql
            from pymysql.cursors import DictCursor
        except ImportError as exc:
            raise ImportError(
                "PyMySQL is required for MySQLDataSource. "
                "Install with: pip install PyMySQL"
            ) from exc

        return pymysql.connect(
            host=self.config.host,
            port=self.config.port,
            user=self.config.user,
            password=self.config.password,
            database=self.config.database,
            charset=self.config.charset,
            cursorclass=DictCursor,
            autocommit=False,
        )
