from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass(slots=True)
class BaseEntity:
    id: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
