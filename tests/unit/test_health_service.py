from app.services.health_service import HealthService


def test_health_service_returns_ok() -> None:
    service = HealthService()
    assert service.status()["status"] == "ok"
