"""PostgreSQL connection settings."""

from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class PostgresConfig:
    host: str = "localhost"
    port: int = 5432
    database: str = "app"
    user: str = "postgres"
    password: str = ""

    @classmethod
    def from_env(cls, prefix: str = "POSTGRES_") -> "PostgresConfig":
        return cls(
            host=os.getenv(f"{prefix}HOST", "localhost"),
            port=int(os.getenv(f"{prefix}PORT", "5432")),
            database=os.getenv(f"{prefix}DB", "app"),
            user=os.getenv(f"{prefix}USER", "postgres"),
            password=os.getenv(f"{prefix}PASSWORD", ""),
        )

    @property
    def dsn(self) -> str:
        return (
            f"host={self.host} port={self.port} dbname={self.database} "
            f"user={self.user} password={self.password}"
        )
