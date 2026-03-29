from app.controllers.health_controller import HealthController


def main() -> None:
    controller = HealthController()
    print(controller.get_health())


if __name__ == "__main__":
    main()
