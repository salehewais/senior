"""Domain entity: pure business object with no framework or DB dependencies."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


@dataclass
class User:
    email: str
    name: str
    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def __post_init__(self) -> None:
        self.email = self.email.strip().lower()
        self.name = self.name.strip()
        if not self.email or "@" not in self.email:
            raise ValueError("email must be a non-empty address")
        if not self.name:
            raise ValueError("name must not be empty")
