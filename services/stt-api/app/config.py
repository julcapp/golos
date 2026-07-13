from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    service_name: str = "Golos STT API"
    max_upload_mb: int = 50
    default_language: str = "ru"
    transcriber_engine: str = "mock"

    model_config = SettingsConfigDict(env_prefix="GOLOS_STT_")


settings = Settings()
