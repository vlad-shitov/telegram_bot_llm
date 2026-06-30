from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "bot-service"
    env: str = "local"

    bot_token: str = Field(default="", validation_alias="TELEGRAM_BOT_TOKEN")
    auth_service_url: str = "http://localhost:8000"

    jwt_secret: str = "change_me_super_secret"
    jwt_alg: str = "HS256"

    rabbitmq_url: str = "amqp://guest:guest@rabbitmq:5672//"
    redis_url: str = "redis://localhost:6379/0"

    openrouter_api_key: str = Field(default="", validation_alias="OPENROUTER_API_KEY")
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_model: str = "openrouter/free"
    openrouter_site_url: str = Field(
        default="https://example.com",
        validation_alias="OPENROUTER_SITE_URL",
    )
    openrouter_app_name: str = Field(
        default="bot-service",
        validation_alias="OPENROUTER_APP_NAME",
    )


settings = Settings()
