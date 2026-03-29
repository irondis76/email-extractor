from app.schemas.health_schema import HealthResponse
from app.services.health_service import HealthService


class CheckHealth:
    def __init__(self, service: HealthService) -> None:
        self._service = service

    def execute(self) -> HealthResponse:
        data = self._service.status()
        return HealthResponse(status=data["status"])
