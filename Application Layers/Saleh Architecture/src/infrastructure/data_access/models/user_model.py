"""Persistence model: row shape used by data sources (not a domain entity)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Mapping


@dataclass
class UserModel:
    id: str
    email: str
    name: str
    created_at: datetime

    @classmethod
    def from_row(cls, row: Mapping[str, Any]) -> "UserModel":
        return cls(
            id=str(row["id"]),
            email=str(row["email"]),
            name=str(row["name"]),
            created_at=row["created_at"],
        )

    def to_params(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "email": self.email,
            "name": self.name,
            "created_at": self.created_at,
        }
