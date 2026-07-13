from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    service_name: str = "Golos STT API"
    max_upload_mb: int = 50
    default_language: str = "ru"
    transcriber_engine: str = "mock"
    model_name: str = "small"
    model_device: str = "cpu"
    model_compute_type: str = "int8"
    model_beam_size: int = 5
    model_vad_filter: bool = True

    model_config = SettingsConfigDict(env_prefix="GOLOS_STT_")


settings = Settings()
