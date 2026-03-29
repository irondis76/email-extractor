from app.services.health_service import HealthService


class HealthController:
    def __init__(self, service: HealthService | None = None) -> None:
        self._service = service or HealthService()

    def get_health(self) -> dict[str, str]:
        return self._service.status()
