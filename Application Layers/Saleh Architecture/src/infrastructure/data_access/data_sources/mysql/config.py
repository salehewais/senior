"""MySQL connection settings."""

from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class MySQLConfig:
    host: str = "localhost"
    port: int = 3306
    database: str = "app"
    user: str = "root"
    password: str = ""
    charset: str = "utf8mb4"

    @classmethod
    def from_env(cls, prefix: str = "MYSQL_") -> "MySQLConfig":
        return cls(
            host=os.getenv(f"{prefix}HOST", "localhost"),
            port=int(os.getenv(f"{prefix}PORT", "3306")),
            database=os.getenv(f"{prefix}DB", "app"),
            user=os.getenv(f"{prefix}USER", "root"),
            password=os.getenv(f"{prefix}PASSWORD", ""),
            charset=os.getenv(f"{prefix}CHARSET", "utf8mb4"),
        )
