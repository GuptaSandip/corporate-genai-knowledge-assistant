from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str
    app_env: str

    openai_api_key: str

    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
