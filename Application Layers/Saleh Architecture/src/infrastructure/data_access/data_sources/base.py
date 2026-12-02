"""Shared data-source contract for relational backends."""

from __future__ import annotations

from abc import ABC, abstractmethod
from contextlib import contextmanager
from typing import Any, Iterator, Mapping, Optional, Sequence


class DataSource(ABC):
    """Minimal connection adapter used by repositories."""

    dialect: str

    @abstractmethod
    def connect(self) -> Any:
        """Open a raw DB-API connection."""

    @contextmanager
    def cursor(self) -> Iterator[Any]:
        connection = self.connect()
        try:
            cursor = connection.cursor()
            try:
                yield cursor
                connection.commit()
            except Exception:
                connection.rollback()
                raise
            finally:
                cursor.close()
        finally:
            connection.close()

    def execute(
        self,
        sql: str,
        params: Optional[Mapping[str, Any] | Sequence[Any]] = None,
    ) -> None:
        with self.cursor() as cursor:
            cursor.execute(sql, params or {})

    def fetch_one(
        self,
        sql: str,
        params: Optional[Mapping[str, Any] | Sequence[Any]] = None,
    ) -> Optional[Mapping[str, Any]]:
        with self.cursor() as cursor:
            cursor.execute(sql, params or {})
            row = cursor.fetchone()
            if row is None:
                return None
            if isinstance(row, Mapping):
                return dict(row)
            columns = [col[0] for col in cursor.description]
            return dict(zip(columns, row))

    def ensure_schema(self, ddl: str) -> None:
        self.execute(ddl)
