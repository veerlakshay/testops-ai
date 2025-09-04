from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = "local"
    secret_key: str = "changeme"
    access_token_expire_minutes: int = 60
    database_url: str
    ai_service_url: str = "http://ai-analysis:8081"
    test_runner_url: str = "http://test-runner:8082"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

