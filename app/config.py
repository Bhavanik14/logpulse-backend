from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "LogPulse Backend"
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/logpulse_db"
    REDIS_URL: str = "redis://localhost:6379/0"
    DISCORD_WEBHOOK_URL: str = "https://discord.com"

    class Config:
        env_file = ".env"

settings = Settings()
