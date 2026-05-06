from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Aqua-Auditor API"
    app_version: str = "1.0.0"

    class Config:
        env_prefix = "AQUA_"

settings = Settings()
