"""SQLite connection settings."""

from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class SQLiteConfig:
    path: str = "data/app.db"

    @classmethod
    def from_env(cls, prefix: str = "SQLITE_") -> "SQLiteConfig":
        return cls(path=os.getenv(f"{prefix}PATH", "data/app.db"))

    def ensure_parent(self) -> None:
        parent = Path(self.path).parent
        if str(parent) not in ("", "."):
            parent.mkdir(parents=True, exist_ok=True)
