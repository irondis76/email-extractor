from dataclasses import dataclass


@dataclass(slots=True)
class HealthResponse:
    status: str
