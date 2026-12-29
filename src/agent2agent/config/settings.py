from functools import lru_cache

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    groq_api_key: str = Field(default="")
    groq_model_id: str = "openai/gpt-oss-120b"
    groq_base_url: str = "https://api.groq.com/openai/v1"
    weather_agent_host: str = "127.0.0.1"
    weather_agent_port: int = Field(default=9001, ge=1, le=65535)
    flights_agent_host: str = "127.0.0.1"
    flights_agent_port: int = Field(default=9002, ge=1, le=65535)
    weather_agent_url: str = "http://127.0.0.1:9001"
    flights_agent_url: str = "http://127.0.0.1:9002"
    a2a_client_timeout: float = Field(default=300.0, gt=0)
    log_level: str = "INFO"
    log_format: str = "json"
    log_payload_limit: int = Field(default=2000, ge=1)
    log_llm_requests: bool = True
    log_llm_responses: bool = True
    log_tool_requests: bool = True
    log_tool_responses: bool = True
    log_a2a_requests: bool = True
    log_a2a_responses: bool = True

    @field_validator("groq_api_key")
    @classmethod
    def strip_api_key(cls, value: str) -> str:
        return value.strip()

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        level = value.upper()
        if level not in {"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"}:
            raise ValueError("LOG_LEVEL must be one of CRITICAL, ERROR, WARNING, INFO, or DEBUG")
        return level


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
