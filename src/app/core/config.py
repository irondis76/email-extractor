from dataclasses import dataclass


@dataclass(slots=True)
class Settings:
    app_name: str = "email-extractor"
    environment: str = "dev"


settings = Settings()
