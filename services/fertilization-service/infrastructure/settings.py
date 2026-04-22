from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    rabbitmq_url: str
    service_port: int = 8005

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()