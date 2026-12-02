"""PostgreSQL data source (psycopg2)."""

from __future__ import annotations

from typing import Any

from src.infrastructure.data_access.data_sources.base import DataSource
from src.infrastructure.data_access.data_sources.postgres.config import (
    PostgresConfig,
)


class PostgresDataSource(DataSource):
    dialect = "postgres"

    def __init__(self, config: PostgresConfig | None = None) -> None:
        self.config = config or PostgresConfig.from_env()

    def connect(self) -> Any:
        try:
            import psycopg2
            from psycopg2.extras import RealDictCursor
        except ImportError as exc:
            raise ImportError(
                "psycopg2 is required for PostgresDataSource. "
                "Install with: pip install psycopg2-binary"
            ) from exc

        return psycopg2.connect(self.config.dsn, cursor_factory=RealDictCursor)
