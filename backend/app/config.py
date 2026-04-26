from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    APP_ENV: str = "development"
    SECRET_KEY: str = ""
    ALLOWED_ORIGINS: list[str] = ["http://localhost:5173"]

    DATABASE_URL: str  # use postgresql+asyncpg:// for the app, Alembic derives sync URL automatically
    REDIS_URL: str
    REDIS_PASSWORD: str = ""

    KAFKA_BOOTSTRAP_SERVERS: str = "localhost:9092"
    KAFKA_CONSUMER_GROUP: str = "iteratun-eval-workers"

    AUTH0_DOMAIN: str
    AUTH0_CLIENT_ID: str
    AUTH0_CLIENT_SECRET: str
    AUTH0_SECRET: str                          # 64-char random string for session encryption
    AUTH0_AUDIENCE: str = "iteratun-api"
    AUTH0_ALGORITHMS: list[str] = ["RS256"]
    APP_BASE_URL: str = "http://localhost:8000"
    FRONTEND_URL: str = "http://localhost:5173"

    JUDGE_LLM_PROVIDER: str = "anthropic"
    ANTHROPIC_API_KEY: str = ""
    OPENAI_API_KEY: str = ""
    JUDGE_MODEL: str = "claude-haiku-4-5-20251001"

    RATE_LIMIT_PER_MINUTE: int = 60
    SDK_RATE_LIMIT_PER_MINUTE: int = 300


settings = Settings()
